from fastapi import FastAPI
from pydantic import BaseModel
import os, json, asyncio
import aioredis, asyncpg

app = FastAPI()
DSN = os.getenv("PG_DSN", "postgresql://postgres:postgres@postgres:5432/cdn")
REDIS = os.getenv("REDIS_URL", "redis://redis:6379/0")

class DomainIn(BaseModel):
    tenant_id: str
    hostname: str
    origin_url: str

async def get_pg():
    conn = await asyncpg.connect(DSN)
    try:
        yield conn
    finally:
        await conn.close()

@app.post("/domains")
async def create_domain(d: DomainIn):
    # Minimal demo: publish an event to Redis (no DB in this minimal image)
    r = await aioredis.from_url(REDIS, decode_responses=True)
    await r.publish("config.events", json.dumps({"type":"domain.created","hostname": d.hostname, "origin": d.origin_url}))
    await r.close()
    return {"ok": True}
