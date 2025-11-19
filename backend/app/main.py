import os
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import json
import logging
from langchain_core.messages import HumanMessage
from app.config import settings
from app.graph import app_graph

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("evidenced-ai")

app = FastAPI(
    title="Evidenced.AI API",
    description="Multi-agent fitness coaching system backend",
    version="0.1.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Evidenced.AI"}

@app.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info(f"WebSocket connection established from {websocket.client.host}")
    try:
        while True:
            data = await websocket.receive_text()
            user_input = json.loads(data).get("message")
            
            if not user_input:
                continue
                
            # Initialize state
            inputs = {"messages": [HumanMessage(content=user_input)]}
            
            # Stream events from the graph
            # We use astate to keep history if needed, but for MVP treating each as fresh or we'd pass history in
            async for event in app_graph.astream(inputs):
                for node_name, node_state in event.items():
                    messages = node_state.get("messages", [])
                    if messages:
                        last_msg = messages[-1]
                        content = last_msg.content
                        
                        # Send "Thinking" log
                        await websocket.send_text(json.dumps({
                            "type": "log",
                            "agent": node_name,
                            "content": content[:200] + "..." if len(content) > 200 else content
                        }))
                        
                        # If it's the final result (from Critic approving or just the end)
                        # For MVP, we'll just send the full content if it's from Critic
                        if node_name == "Critic" and "APPROVED" in content:
                             await websocket.send_text(json.dumps({
                                "type": "response",
                                "content": content
                            }))
                        # Or if we reached the end of chain and no approval (unexpected)
            
            # Send final done message
            await websocket.send_text(json.dumps({
                "type": "status",
                "content": "Done"
            }))
            
    except WebSocketDisconnect as e:
        logger.info(f"Client disconnected: {e.code} - {e.reason}")
    except Exception as e:
        logger.error(f"WebSocket Error: {e}", exc_info=True)
        try:
            await websocket.send_text(json.dumps({
                "type": "error",
                "content": str(e)
            }))
        except Exception:
            # Connection might be already closed
            pass
