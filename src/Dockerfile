FROM python:3.13-slim

# Устанавливаем postgresql-client для pg_isready
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml poetry.lock README.md ./

RUN pip install poetry

RUN poetry config virtualenvs.create false

COPY . .

RUN poetry install --no-root

ENV PYTHONPATH=/app/src

# Копируем и делаем исполняемым entrypoint скрипт
COPY src/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]