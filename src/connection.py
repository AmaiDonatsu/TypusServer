from fastapi import WebSocket
from typing import List, Optional

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.streamer: Optional[WebSocket] = None 
    
    async def connect_viewer(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"👁️ Viewer conectado. Total viewers: {len(self.active_connections)}")
    
    async def connect_streamer(self, websocket: WebSocket):
        await websocket.accept()
        self.streamer = websocket
        print("📱 Streamer (Android) conectado!")
    
    def disconnect_viewer(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        print(f"👋 Viewer desconectado. Total viewers: {len(self.active_connections)}")
    
    def disconnect_streamer(self):
        self.streamer = None
        print("📱 Streamer desconectado")
    
    async def broadcast_frame(self, message: str):
        """Envía el frame a todos los viewers conectados"""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                # Marcar para remover después
                disconnected.append(connection)
                print(f"⚠️ Error enviando frame a viewer: {e}")
        
        # Remover conexiones fallidas
        for connection in disconnected:
            if connection in self.active_connections:
                self.active_connections.remove(connection)