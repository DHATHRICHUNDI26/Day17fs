from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.connection import create_tasks_table, engine
from routers import tasks, auth, ai


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tasks_table()
    yield
    await engine.dispose()


app = FastAPI(title="Task Management API", lifespan=lifespan)

app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(ai.router)


@app.get("/")
def root():
    return {"message": "Task Management API is running"}