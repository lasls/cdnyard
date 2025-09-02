local _M = {}
local http = require 'resty.http'
local cjson = require 'cjson.safe'
local dict = ngx.shared.dict_cache
local ETCD = os.getenv('ETCD_ENDPOINT') or 'http://etcd:2379'

local function fetch(host)
  local httpc = http.new()
  local res, err = httpc:request_uri(ETCD..'/v3/kv/range', {
    method = 'POST',
    body = cjson.encode({key = ngx.encode_base64('/cdn/config/'..host)}),
    headers = {['Content-Type']='application/json'}
  })
  if not res or res.status ~= 200 then
    return { origin = 'http://127.0.0.1:8080' }
  end
  local data = cjson.decode(res.body) or {}
  if not data.kvs or #data.kvs==0 then
    return { origin = 'http://127.0.0.1:8080' }
  end
  local val = ngx.decode_base64(data.kvs[1].value)
  dict:set('cfg:'..host, val, 5)
  return cjson.decode(val)
end

function _M.get_domain()
  local host = ngx.var.host or 'localhost'
  local cached = dict:get('cfg:'..host)
  if cached then return cjson.decode(cached) end
  return fetch(host)
end

return _M
