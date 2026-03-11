# Docker Template For This Project (Django + Celery + Redis)

Этот файл сделан как шаблон под твой проект, чтобы ты мог спокойно объяснять Docker студентам и переписывать по шагам.

## 1) Архитектура

Сервисы:
- `web` -> Django API (`runserver` на `8000`)
- `redis` -> брокер и backend для Celery
- `celery_worker` -> выполняет фоновые задачи
- `celery_beat` -> запускает периодические задачи (по расписанию)

Поток:
- HTTP запросы идут в `web`
- `web` кладет задачу в Redis
- `celery_worker` берет задачу из Redis и выполняет
- (опционально) `celery_beat` создает периодические задачи

## 2) Шаблон `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 3) Шаблон `docker-compose.yml`

```yaml
version: "3.9"

services:
  web:
    build: .
    container_name: drf_web
    command: python manage.py runserver 0.0.0.0:8000
    ports:
      - "8000:8000"
    env_file:
      - .env
    volumes:
      - .:/app
    depends_on:
      - redis

  redis:
    image: redis:7-alpine
    container_name: drf_redis
    ports:
      - "6379:6379"

  celery_worker:
    build: .
    container_name: drf_celery_worker
    command: celery -A core worker -l info
    env_file:
      - .env
    volumes:
      - .:/app
    depends_on:
      - redis
      - web

  celery_beat:
    build: .
    container_name: drf_celery_beat
    command: celery -A core beat -l info
    env_file:
      - .env
    volumes:
      - .:/app
    depends_on:
      - redis
      - web
```

## 4) Шаблон `.dockerignore`

```gitignore
venv/
__pycache__/
*.pyc
*.pyo
*.pyd
.git/
.idea/
.vscode/
db.sqlite3
media/
```

## 5) Что нужно поменять в `settings.py` для Docker

Сейчас у тебя Redis прописан на `127.0.0.1`, но в Docker сервисы общаются по имени контейнера.
Для compose-архитектуры сделай так:

```python
CELERY_BROKER_URL = "redis://redis:6379/0"
CELERY_RESULT_BACKEND = "redis://redis:6379/1"
```

## 6) Команды для показа студентам

```bash
docker compose build
docker compose up
```

В отдельном терминале:

```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Остановка:

```bash
docker compose down
```

## 7) Как объяснять на занятии (короткий скрипт)

1. `Dockerfile` объясняет, как собрать образ приложения.
2. `docker-compose.yml` поднимает сразу все сервисы проекта.
3. `web` = API, `redis` = очередь, `celery_worker` = фоновые задачи.
4. Контейнеры не используют `localhost` друг друга, они используют имена сервисов (`redis`, `web`).
5. `volumes` нужны, чтобы изменения кода сразу были видны в контейнере.

## 8) Минимальная проверка после запуска

- Открыть `http://localhost:8000/swagger/`
- Проверить логи воркера:

```bash
docker compose logs -f celery_worker
```

- Проверить, что Redis жив:

```bash
docker compose exec redis redis-cli ping
```

Ожидаемый ответ: `PONG`.
