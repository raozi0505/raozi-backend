from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# 1. 配置跨域，允许 GitHub Pages 的域名访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://raozi0505.github.io",  # 你的 GitHub Pages 域名
        "http://localhost:63342",       # 本地开发时的地址
        "http://127.0.0.1:8000"         # 本地调试地址
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. 定义留言数据模型
class Message(BaseModel):
    name: str
    content: str

# 3. 存储留言（这里用列表模拟，重启会清空；后续可以换成数据库）
messages = []

# 4. 提交留言接口
@app.post("/submit")
async def submit_message(msg: Message = Body(...)):
    messages.append({
        "name": msg.name,
        "content": msg.content
    })
    print(f"收到留言：{msg.name} - {msg.content}")
    return {"status": "success", "msg": "提交成功"}

# 5. 可选：获取所有留言的接口（如果需要展示）
@app.get("/messages")
async def get_messages():
    return {"messages": messages}

# 本地运行时的入口
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)