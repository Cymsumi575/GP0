from fastapi import FastAPI
import uvicorn
from LLM_answer_stream import LLM_answer_stream
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/html", StaticFiles(directory="html"))

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/home")
async def home():
    return {"message": "Home"}

@app.get("/chat/{question}")
async def chat(question: str):
    print(f"收到问题: {question}")
    # 使用 StreamingResponse 返回异步生成器
    return StreamingResponse(LLM_answer_stream(question), media_type="text/event-stream")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)