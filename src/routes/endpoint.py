from src.connection import ConnectionManager
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import json

router = APIRouter()
manager = ConnectionManager()

templates = Jinja2Templates(directory="template")

@router.websocket("/ws/stream")
async def websocket_stream_endpoint(websocket: WebSocket):
    await manager.connect_streamer(websocket)
    try:
        while True:
            #  android frame
            data = await websocket.receive_text()
            
            # Broadcast a todos los viewers
            await manager.broadcast_frame(data)
            
            frame_data = json.loads(data)
            if frame_data.get("frame_number", 0) % 15 == 0:  # Cada segundo a 15fps
                print(f"📸 Frame {frame_data.get('frame_number')} enviado a {len(manager.active_connections)} viewers")
    
    except WebSocketDisconnect:
        manager.disconnect_streamer()
        print("⚠️ Streamer se desconectó")

@router.websocket("/ws/view")
async def websocket_view_endpoint(websocket: WebSocket):
    await manager.connect_viewer(websocket)
    try:
        while True:
            
            await websocket.receive_text()
    
    except WebSocketDisconnect:
        manager.disconnect_viewer(websocket)


@router.get("/")
async def get(request: Request):
    return templates.TemplateResponse("screen_stream_viewer.html", {"request": request})

