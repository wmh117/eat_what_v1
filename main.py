"""
主应用入口文件
- 创建 FastAPI 应用实例
- 配置 CORS 跨域中间件
- 挂载前端静态文件
- 注册 API 路由
"""
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
import random
from routers import foods
from database import get_db
import models, schemas
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(title="吃什么 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(foods.router)

# 挂载前端静态文件（整个 dist 目录）
frontend_dist = os.path.join(os.path.dirname(__file__), "frontend", "dist")
app.mount("/assets", StaticFiles(directory=os.path.join(frontend_dist, "assets")), name="assets")

@app.get("/")
async def root():
    return FileResponse(os.path.join(frontend_dist, "index.html"))

@app.get("/favicon.svg")
async def favicon():
    return FileResponse(os.path.join(frontend_dist, "favicon.svg"))

@app.get("/icons.svg")
async def icons():
    return FileResponse(os.path.join(frontend_dist, "icons.svg"))

@app.get("/{full_path:path}")
async def catch_all(full_path: str):
    return FileResponse(os.path.join(frontend_dist, "index.html"))
