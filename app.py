from fastapi.responses import FileResponse
import fastapi
from mcp_client.chatbot import chat

app = fastapi.FastAPI()


@app.get("/")
def index():
    return FileResponse("index.html")


@app.post("/chat")
def chat_endpoint(message: str):
    return chat(message)