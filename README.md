# Deribit Index Price Collector (Junior Backend Task)

Репозиторий содержит реализацию задания: клиент Deribit, сохраняющий индексные цены `btc_usd` и `eth_usd` каждую минуту, и внешнее API на FastAPI.

## Что включено
- Асинхронный клиент на `aiohttp` для Deribit (JSON-RPC v2 `public/get_index_price`).
- Celery + Redis для периодических задач (beat + worker).
- FastAPI с тремя обязательными GET-эндпоинтами:
  - `/prices/all?ticker=...`
  - `/prices/latest?ticker=...`
  - `/prices/by_date?ticker=...&start=...&end=...`
- PostgreSQL как постоянное хранилище (asyncpg + SQLAlchemy async).
- Пример тестов с `pytest` и `pytest-asyncio`.
- Dockerfile и docker-compose для локального запуска.

## Быстрый старт (docker)
1. Скопируйте `.env.example` → `.env` и при необходимости отредактируйте.
2. Поднять всё: `docker-compose up --build`
3. API доступен: `http://localhost:8000`
   - `GET /prices/all?ticker=btc_usd`
   - `GET /prices/latest?ticker=btc_usd`
   - `GET /prices/by_date?ticker=btc_usd&start=...&end=...`

## Запуск тестов
Локально (если установлен Python + зависимости):
```
pytest -q
```
В CI мы запускаем `pytest` в контейнере.

## GitLab CI (см. `.gitlab-ci.yml`)
CI выполняет:
- Сборку образа
- Запуск тестов
- (опционально) push в registry при успехе

## Design decisions
1. **Асинхронный стек:** FastAPI + async SQLAlchemy + aiohttp — неблокирующий I/O, упрощает масштабирование и повышает отзывчивость.
2. **Celery + Redis:** Celery — стандартный инструмент для периодических фоновых задач; Redis выбран как надежный брокер.
3. **Использование `asyncio.run` в Celery task:** Celery worker — синхронный процесс; чтобы использовать асинхронные библиотеки (`aiohttp`, async SQLAlchemy`) внутри задачи, применён синхронный wrapper `asyncio.run(...)`. Это упрощает разработку и тестирование, сохраняя преимущества async.
4. **Testnet Deribit:** По умолчанию используется `https://test.deribit.com` — безопасно для тестирования. В `.env` легко переключить на прод.
5. **Timestamp:** unix epoch (сек) — простая фильтрация и портируемость.
6. **Отсутствие глобальных переменных:** все конфигурации через Pydantic `BaseSettings` и переменные окружения.

## Что можно улучшить
- Добавить Alembic миграции.
- Расширенные unit/integration тесты (мокирование сетевого слоя).
- Обработка retry/backoff при сетевых ошибках.
- Пагинация и лимиты для `/prices/all`.
