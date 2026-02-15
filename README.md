# Orders & Payments API

Сервис заказов и платежей: создание платежей по заказу (наличные и эквайринг) и возврат платежей. REST API на FastAPI, PostgreSQL, слоистая архитектура (domain / application / infrastructure).

## Стек

- **Python 3.14**, **FastAPI**, **Pydantic**
- **PostgreSQL** (asyncpg), **SQLAlchemy** (async), сырые SQL-запросы в репозиториях
- **Alembic** — миграции
- **httpx** — HTTP-клиент для банковского API (singleton на приложение)
- **pytest**, **pytest-asyncio** — unit-тесты

## Структура проекта

```
src/
├── api/                    # REST: роуты, схемы, зависимости, обработка ошибок
├── application/            # Use cases (создание и возврат платежа)
├── core/                   # Конфиг, подключение к БД
├── domain/                 # Сущности, репозитории (Protocol), сервисы, исключения
├── infrastructure/         # Реализации репозиториев (сырой SQL), модели БД
├── alembic/                # Миграции
└── main.py                 # Точка входа, lifespan (HTTP-клиент для bank API)

tests/
├── conftest.py             # Env для тестов, pythonpath
└── unit/                   # Unit-тесты (domain, application)

infra/
└── docker-compose.yml      # PostgreSQL для разработки
```

## Запуск

### 1. Окружение и зависимости

```bash
uv sync
```

### 2. Переменные окружения

В корне или в `src/` создайте `.env` (или экспортируйте переменные):

```env
BANK_API_URL=http://bank-api.example
POSTGRES_DB=orders
POSTGRES_USER=orders
POSTGRES_PASSWORD=orders
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
DEBUG=false
```

### 3. БД

Поднять PostgreSQL (например, через docker-compose):

```bash
cd infra && docker compose up -d
```

Применить миграции (из корня проекта, если `alembic.ini` в `src/` — перейти в `src/`):

```bash
cd src && uv run alembic upgrade head
```

### 4. Приложение

```bash
cd src && uv run uvicorn main:app --reload
```

По умолчанию: `http://127.0.0.1:8000`. Документация: `/docs`, `/redoc`.

## Тесты

Из корня проекта (в `conftest` заданы переменные окружения для тестов):

```bash
uv run pytest tests/ -v
```