# Архитектура

## Цель
Собрать расширяемую базу для двух микросервисов (`users`, `todo`) с разделением по слоям и явными границами зависимостей.

## Принципы
- **DDD**: доменная модель и бизнес-правила в `domain`.
- **Clean Architecture**: зависимости направлены внутрь (от инфраструктуры к домену через интерфейсы).
- **DI**: зависимости собираются в `infrastructure/di/container.py`.
- **UoW**: use-case работает через абстракцию Unit of Work.
- **Microservices**: каждый сервис автономен и запускается отдельно.

## Слои (внутри каждого сервиса)
- `domain/`
  - `entities/` — сущности и value objects
  - `repositories/` — доменные интерфейсы репозиториев
- `application/`
  - `dto/` — входные/выходные модели use-case
  - `use_cases/` — оркестрация бизнес-операций
  - `ports/` — интерфейсы (включая UoW)
- `infrastructure/`
  - `repositories/` — реализации интерфейсов (in-memory сейчас)
  - `uow/` — реализации Unit of Work
  - `di/` — composition root
- `presentation/`
  - `api/` — FastAPI роутеры и зависимости

## Границы и зависимости
Разрешено:
- `presentation -> application`
- `application -> domain`
- `infrastructure -> application/domain`

Запрещено:
- `domain -> infrastructure/presentation`
- `application -> presentation`

## UoW-паттерн
Use-case получает `uow` через DI:
1. `async with uow:`
2. обращение к репозиториям через `uow.<repo>`
3. `await uow.commit()` при успешной операции
4. rollback в `__aexit__` при исключениях

## DI
В каждом сервисе есть `Container`, который собирает:
- репозитории
- UoW factory
- use-cases

`presentation` получает use-case через dependency-функции.

## Следующие шаги
- Текущее хранение: одна SQLite БД `data/app.db` для двух сервисов.
- Добавить PostgreSQL + SQLAlchemy реализации репозиториев.
- Добавить миграции (Alembic) на сервис.
- Добавить auth и межсервисные события (outbox + broker).
