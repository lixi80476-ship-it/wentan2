from fastapi import FastAPI
from db.database import init_db
app = FastAPI(title="WenTan API")

@app.get("/")
def read_root():
    return {"message": "WenTan API is running"}
# 这个不是一个路由 程序启动的时候自动执行 on_event
@app.on_event("startup")
async def startup():
  init_db()