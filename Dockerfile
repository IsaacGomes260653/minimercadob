FROM python:3.12-slim AS builder

WORKDIR /app
COPY requirements-dev.txt requirements.txt ./
RUN python -m pip install --upgrade pip && python -m pip install --prefix=/install -r requirements.txt

COPY . .
RUN python -m compileall -q app scripts tasks.py

FROM python:3.12-slim

# CVE-2026-85091 (zlib1g) e CVE-2026-124851 (libzstd1): a base ainda traz as
# versões vulneráveis; aplica as correções do Debian
RUN apt-get update \
 && apt-get install -y --no-install-recommends --only-upgrade zlib1g libzstd1 \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ENV PORT=3000
ENV DATABASE_URL=sqlite:///data/devops_market.db

COPY --from=builder /install /usr/local
COPY . .

RUN mkdir -p data

# Revisão gravada na imagem pela pipeline (--build-arg); o /api/health devolve
# esses valores. Sem build-arg (build local), ficam "local" e "1.0.0".
ARG COMMIT_SHA=local
ARG APP_VERSION=1.0.0
ENV COMMIT_SHA=${COMMIT_SHA} \
    APP_VERSION=${APP_VERSION}

EXPOSE 3000
CMD ["sh", "-c", "python tasks.py db-seed && python -m app.core.server"]
