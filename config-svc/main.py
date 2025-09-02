import asyncio, os, json
import aioredis
from etcd3aio import Client

REDIS = os.getenv("REDIS_URL", "redis://redis:6379/0")
ETCD_HOST = os.getenv("ETCD_HOST", "etcd")
ETCD_PORT = int(os.getenv("ETCD_PORT", "2379"))

async def write_etcd(hostname, data):
    etcd = Client(host=ETCD_HOST, port=ETCD_PORT)
    key = f"/cdn/config/{hostname}"
    await etcd.put(key, json.dumps(data))
    await etcd.close()

async def main():
    r = await aioredis.from_url(REDIS, decode_responses=True)
    pubsub = r.pubsub()
    await pubsub.subscribe("config.events")
    print("config-svc: subscribed to config.events")
    async for msg in pubsub.listen():
        if msg['type'] != 'message':
            continue
        evt = json.loads(msg['data'])
        hostname = evt.get('hostname')
        origin = evt.get('origin', 'http://127.0.0.1:8080')
        conf = {"hostname": hostname, "origin": origin, "cache_rules": []}
        print("writing config to etcd for", hostname)
        await write_etcd(hostname, conf)

asyncio.run(main())
