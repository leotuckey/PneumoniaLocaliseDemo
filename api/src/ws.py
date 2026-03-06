import asyncio
import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from api.config import INGEST_TOKEN
from api.src.models.schemas import MetricPoint
from api.src.services.metrics_store import metrics_store

router = APIRouter()

dashboard_clients: set[WebSocket] = set()
broadcast_queue: asyncio.Queue[dict] = asyncio.Queue()


async def broadcast_loop():
    while True:
        msg = await broadcast_queue.get()
        dead = set()
        for ws in dashboard_clients:
            try:
                await ws.send_json(msg)
            except Exception:
                dead.add(ws)
        dashboard_clients -= dead


@router.websocket("/ws/ingest")
async def ws_ingest(websocket: WebSocket, token: str = Query("")):
    if token != INGEST_TOKEN:
        await websocket.close(code=4003)
        return

    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            point = MetricPoint(**data)
            metrics_store.add(point)
            await broadcast_queue.put(data)
    except WebSocketDisconnect:
        pass


@router.websocket("/ws/dashboard")
async def ws_dashboard(websocket: WebSocket):
    await websocket.accept()
    dashboard_clients.add(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        dashboard_clients.discard(websocket)
