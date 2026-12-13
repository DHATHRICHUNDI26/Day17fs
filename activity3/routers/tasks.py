
import asyncio

from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from database.connection import AsyncSessionLocal

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/")
async def create_task(title: str, description: str = ""):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("INSERT INTO tasks (title, description) VALUES (:title, :description)"),
            {"title": title, "description": description}
        )
        await session.commit()

        return {
            "message": "Task created successfully",
            "task_id": result.lastrowid
        }


@router.get("/")
async def get_tasks():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT * FROM tasks"))
        return [dict(row) for row in result.mappings().all()]


@router.get("/slow")
async def slow_tasks():
    await asyncio.sleep(0.2)

    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT * FROM tasks"))
        return {
            "tasks": [dict(row) for row in result.mappings().all()],
            "message": "Slow endpoint completed"
        }


@router.get("/{task_id}")
async def get_task(task_id: int):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("SELECT * FROM tasks WHERE id = :id"),
            {"id": task_id}
        )
        row = result.mappings().first()

        if row is None:
            raise HTTPException(status_code=404, detail="Task not found")

        return dict(row)


@router.delete("/{task_id}")
async def delete_task(task_id: int):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("DELETE FROM tasks WHERE id = :id"),
            {"id": task_id}
        )
        await session.commit()

        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        return {"message": "Task deleted successfully"}
