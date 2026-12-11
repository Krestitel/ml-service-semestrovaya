# Семестровая работа: ML-сервис с веб-интерфейсом

## Автор
Студент: Федешов Д.К.

## Описание проекта
Разработана система, предоставляющая доступ к модели машинного обучения через веб-интерфейс. 
Система состоит из трех компонентов:
1. **PostgreSQL** — реляционная база данных для хранения пользователей и истории запросов.
2. **FastAPI (ML API)** — сервис, загружающий ML-модель и предоставляющий эндпоинты для предсказаний.
3. **Flask (Web App)** — веб-приложение с регистрацией, авторизацией и формой для ввода данных.

## Архитектура
Код разделен на слои:
- `app/domain` — бизнес-сущности и правила (не зависят от БД и фреймворков).
- `app/infrastructure` — работа с БД (SQLAlchemy), загрузка ML-модели.
- `app/services` — оркестрация use-cases (внедрение зависимостей через `Depends`).
- `app/api` — обработчики HTTP-запросов (Flask-роуты, FastAPI-роуты).

## Стек технологий
- Python 3.11+
- FastAPI + Uvicorn (ML API)
- Flask + Flask-SQLAlchemy (Web App)
- PostgreSQL + SQLAlchemy (БД)
- scikit-learn + joblib (ML-модель)
- Alembic (миграции БД)
- Docker + docker-compose (конфигурация готова)

## Инструкция по запуску (локально, без Docker)

1. Установите зависимости:
   ```bash
   uv sync
2. Создайте базу данных в PostgreSQL (например, `ml_service_db`).

3. Настройте файл `.env` (пример):
   SECRET_KEY=super_secret_key_123
   DATABASE_URL=postgresql+psycopg2://postgres:1234qwer@localhost:5432/ml_service_db
   ML_API_URL=http://127.0.0.1:8000

4. Запустите FastAPI (в первом терминале):
   uv run uvicorn app.api.fastapi_app:app --reload

5. Запустите Flask (во втором терминале):
   uv run python -m app.api.flask_app

6. Откройте в браузере:
   Flask: http://127.0.0.1:5000
   FastAPI (Swagger): http://127.0.0.1:8000/docs

## Запуск через Docker (конфигурация готова)
В проекте есть `Dockerfile.fastapi`, `Dockerfile.flask` и `docker-compose.yml`.

**Важное примечание:** Конфигурация Docker полностью подготовлена. Однако на моем компьютере запуск Docker не производился из-за проблем с виртуализацией Windows 10 (Не устанавливается компонент VirtualMachinePlatform).

Для запуска на исправной машине достаточно выполнить:
   docker compose up --build

После этого приложение будет доступно по адресу http://localhost:5000.

## Тестирование
Запуск тестов:
   uv run pytest

## Скриншоты работы
![img.png](img.png)
![img_1.png](img_1.png)
![img_2.png](img_2.png)

