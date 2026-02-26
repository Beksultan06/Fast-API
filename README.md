# FastAPI Architecture (Monorepo)

Каркас pet-проекта на FastAPI с фокусом на:
- DDD
- Clean Architecture
- DI
- UoW
- Микросервисный подход

## Сервисы
- `users-service` — управление пользователями
- `todo-service` — todo-листы (требует авторизацию)

## База данных
- Используется одна общая SQLite БД для двух сервисов: `data/app.db`.
- Путь можно переопределить через `APP_SQLITE_PATH`.

## Документация
- [Обзор архитектуры](docs/architecture/overview.md)
- [Описание сервисов](docs/architecture/services.md)

## Быстрый старт (локально)

### Запуск обеих сервисов одной командой
```bash
make run
```
При запуске через `make run`:
- автоматически создается `.venv` (если его нет),
- ставятся зависимости в `.venv`,
- поднимаются оба сервиса с одной БД `data/app.db`.

### Либо по отдельности
```bash
cd services/users
../.venv/bin/python -m pip install -e .
APP_SQLITE_PATH=../../data/app.db ../.venv/bin/python -m uvicorn src.main:app --reload --port 8001
```

```bash
cd services/todo
../.venv/bin/python -m pip install -e .
APP_SQLITE_PATH=../../data/app.db ../.venv/bin/python -m uvicorn src.main:app --reload --port 8002
```

## Быстрый старт (Docker Compose)
```bash
make up
```

## Endpoint'ы
- `GET /health`
- `GET /api/v1/users` / `POST /api/v1/users` (users-service)
- `GET /api/v1/users/{user_id}` (users-service)
- `GET /api/v1/todos` / `POST /api/v1/todos` (todo-service, только с auth)

## Авторизация todo-service
- Заголовок `Authorization: Bearer dev-token` (или значение `TODO_API_TOKEN`)
- Заголовок `X-User-Id: <uuid пользователя>`
- При каждом запросе `todo-service` проверяет существование пользователя в `users-service`.
