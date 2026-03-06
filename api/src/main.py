import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.config import CORS_ORIGINS
from api.src.ws import router as ws_router, broadcast_loop
from api.src.routes.orchestration import router as orch_router
from api.src.routes.replay import router as replay_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(broadcast_loop())
    yield
    task.cancel()


app = FastAPI(title="Pneumonia Demo API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ws_router)
app.include_router(orch_router)
app.include_router(replay_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
