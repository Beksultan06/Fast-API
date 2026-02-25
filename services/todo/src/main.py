from fastapi import FastAPI

from src.infrastructure.db.sqlite import get_db_path, init_todos_schema
from src.presentation.api.router import router as todo_router

app = FastAPI(title='todo-service', version='0.1.0')


@app.on_event('startup')
async def on_startup() -> None:
    init_todos_schema(get_db_path())


@app.get('/health', tags=['health'])
async def health() -> dict[str, str]:
    return {'status': 'ok', 'service': 'todo-service'}


app.include_router(todo_router)
