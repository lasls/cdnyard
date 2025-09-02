# cdnyard - CDN MVP (minimal)

This repository contains a minimal, runnable skeleton of the CDN system described.
It is intended as a starting point / PoC. To run locally you'll need Docker and
docker-compose.

Structure:
- control-api/: FastAPI control plane minimal example
- config-svc/: configuration service (listens Redis events)
- edge-gw/: OpenResty config + minimal Lua scripts
- docker-compose.yml: minimal services to bring up (Postgres, Redis, etcd, edge)

NOTE: This is a compact demo. For production hardening, follow the full doc.
