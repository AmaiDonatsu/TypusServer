from fastapi import FastAPI

from src.routes.endpoint import router as websocket_router
from src.routes.endpoint import manager

app = FastAPI(title="Screen Streaming Server")

# Incluir las rutas de WebSocket
app.include_router(websocket_router, tags=["websocket"])

# Endpoint de salud (para verificar que el server está vivo)
@app.get("/health")
async def health():
    return {
        "status": "ok",
        "streamers": 1 if manager.streamer else 0,
        "viewers": len(manager.active_connections)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)