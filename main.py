from fastapi import FastAPI
from config.settings import settings

app = FastAPI(title=settings.app_name)

@app.get("/config")
def get_config():
    return {
        "port": settings.port,
        "env": settings.env,
        "debug": settings.debug,
        "redis": settings.redis_url,
    }