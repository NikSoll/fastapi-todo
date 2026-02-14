from fastapi import FastAPI
from tasks import router as tasks_router

app = FastAPI()

app.include_router(tasks_router)

@app.get("/")
async def root():
    return {"message": "Hello, World! Мой To-Do API работает!"}