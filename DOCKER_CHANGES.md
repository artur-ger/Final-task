# Изменения для работы через Docker

## Измененные файлы:

### 1. `docker-compose.yml`
- ✅ Добавлен healthcheck для PostgreSQL
- ✅ Приложение ждет готовности БД (`condition: service_healthy`)
- ✅ Добавлен `restart: on-failure`

### 2. `src/Dockerfile`
- ✅ Установлен `postgresql-client` для проверки готовности БД
- ✅ Добавлен `entrypoint.sh` для автоматических миграций

### 3. `src/entrypoint.sh` (новый файл)
- ✅ Ожидание готовности PostgreSQL
- ✅ Автоматический запуск миграций (`alembic upgrade head`)
- ✅ Запуск приложения

### 4. `src/app/configs/app.py`
- ✅ Приоритет переменной окружения `DATABASE_URL`
- ✅ Поддержка Docker-переменных

### 5. Все роутеры (`auth.py`, `post_api.py`, `comment_api.py`, `subscription_api.py`)
- ✅ Убраны дублирующиеся префиксы

---

## Команды для работы с Docker:

### Запуск проекта:
```bash
docker-compose up --build
```

### Остановка:
```bash
docker-compose down
```

### Полная очистка (включая volumes):
```bash
docker-compose down -v
```

### Просмотр логов:
```bash
docker-compose logs -f app
docker-compose logs -f pg_db
```

### Выполнение миграций вручную (если нужно):
```bash
docker-compose exec app alembic upgrade head
```

### Подключение к БД:
```bash
docker-compose exec pg_db psql -U user -d mfti_db
```

### Запуск тестов в контейнере:
```bash
docker-compose exec app pytest -v
```

---

## Структура Docker:

```
┌─────────────────┐
│   app (Python)  │
│   Port: 8000    │
│                 │
│ - FastAPI       │
│ - Alembic       │
│ - SQLAlchemy    │
└────────┬────────┘
         │
         │ DATABASE_URL
         │ postgresql+asyncpg://user:password@pg_db:5432/mfti_db
         │
         ▼
┌─────────────────┐
│  pg_db (Postgres)│
│   Port: 5432    │
│                 │
│ DB: mfti_db     │
│ User: user      │
│ Pass: password  │
└─────────────────┘
```

---

## Проверка работоспособности:

1. **Swagger UI:** http://localhost:8000/api/docs
2. **Проверка здоровья БД:**
   ```bash
   docker-compose exec pg_db pg_isready -U user -d mfti_db
   ```
3. **Проверка таблиц:**
   ```bash
   docker-compose exec pg_db psql -U user -d mfti_db -c "\dt"
   ```

---

## Частые проблемы и решения:

### Проблема: "Connection refused"
**Решение:** Убедитесь, что БД запущена и прошла healthcheck:
```bash
docker-compose ps
```

### Проблема: "Migration already applied"
**Решение:** Это нормально, значит миграции уже выполнены.

### Проблема: Порт 5432 или 8000 занят
**Решение:** Измените порты в `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # Внешний порт 8001
```

### Проблема: Нужно пересоздать БД
**Решение:**
```bash
docker-compose down -v  # Удалить volumes
docker-compose up --build
```

---

## Готово! 🎉

Теперь проект корректно работает через Docker с:
- ✅ Автоматическими миграциями
- ✅ Правильными URL маршрутами
- ✅ Ожиданием готовности БД
- ✅ Переменными окружения

