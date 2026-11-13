from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import FileResponse
from database import create_db_and_tables
from routes import router as expenses_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="Personal Expense Tracker API", lifespan=lifespan)
app.include_router(expenses_router)

@app.get("/")
def serve_ui():
    return FileResponse("index.html")