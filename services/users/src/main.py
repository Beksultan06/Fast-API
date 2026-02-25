from fastapi import FastAPI

from src.infrastructure.db.sqlite import get_db_path, init_users_schema
from src.presentation.api.router import router as users_router

app = FastAPI(title='users-service', version='0.1.0')


@app.on_event('startup')
async def on_startup() -> None:
    init_users_schema(get_db_path())


@app.get('/health', tags=['health'])
async def health() -> dict[str, str]:
    return {'status': 'ok', 'service': 'users-service'}


app.include_router(users_router)
