FROM node:24-bookworm-slim AS web
WORKDIR /app
COPY package*.json ./
RUN --mount=type=secret,id=ca if [ -f /run/secrets/ca ]; then export NODE_EXTRA_CA_CERTS=/run/secrets/ca; fi; npm ci
COPY frontend frontend
COPY vite.config.js tsconfig.json ./
CMD ["npm","run","dev"]

FROM python:3.12-slim AS api
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=secret,id=ca if [ -f /run/secrets/ca ]; then export PIP_CERT=/run/secrets/ca; fi; python -m pip install --no-cache-dir -r requirements.txt
COPY --from=web /app/node_modules/swagger-ui-dist node_modules/swagger-ui-dist
COPY api.py alembic.ini ./
COPY data data
COPY migrations migrations
COPY backend backend
CMD ["sh","-c","alembic upgrade head && python api.py && python -m uvicorn api:app --host 0.0.0.0 --port 8000"]
