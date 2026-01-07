FROM python:3.14-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:0.9.22 /uv /uvx /bin/

WORKDIR /app

ADD pyproject.toml uv.lock /

RUN uv export -o requirements.txt --no-hashes --no-dev


FROM python:3.14-slim AS runner

RUN apt-get update && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY --from=builder /app/requirements.txt .

ADD . .

RUN pip install --no-cache-dir -r requirements.txt

ENV TZ=Asia/Hong_Kong

EXPOSE 8000

ENTRYPOINT ["uvicorn", "app.main:app_factory", "--host", "0.0.0.0", "--port", "8000", "--factory"]
