# FastAPI Demo - Server Compass

> A production-ready FastAPI application template for self-hosting with [Server Compass](https://servercompass.app/)

Deploy this FastAPI application to any VPS in minutes. Server Compass is the modern way to self host FastAPI applications - no Kubernetes expertise required.

## Quick Start

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000

## Endpoints

| Method | Path       | Description                        |
|--------|------------|------------------------------------|
| GET    | `/`        | HTML page showing public env vars  |
| GET    | `/api/env` | JSON list of public env vars       |
| GET    | `/health`  | Health check (`{"status":"ok"}`)   |
| GET    | `/docs`    | Interactive Swagger UI             |

## Environment Variables

| Variable        | Required | Description                          |
|-----------------|----------|--------------------------------------|
| `APP_NAME`      | No       | Display name shown on the home page  |
| `API_URL`       | No       | Base URL for the Server Compass API  |
| `ENVIRONMENT`   | No       | Runtime environment (e.g. production)|
| `VERSION`       | No       | Application version string           |
| `DATABASE_URL`  | No       | PostgreSQL connection string (private)|
| `API_SECRET_KEY`| No       | Secret key for API auth (private)    |

`DATABASE_URL` and `API_SECRET_KEY` are loaded from the environment but are never exposed to the browser or the `/api/env` endpoint.

## Docker

Build and run with Docker:

```bash
# Build
docker build -t servercompass-fastapi-demo .

# Run
docker run -p 8000:8000 --env-file .env servercompass-fastapi-demo
```

Open http://localhost:8000

The image uses a two-stage build: dependencies are compiled in a `builder` stage and only the final artifacts are copied into the slim runtime image, keeping the image small and builds fast.

## Deploy to Your VPS

Deploy this FastAPI application to any VPS in minutes with [Server Compass](https://servercompass.app/) - the modern way to install FastAPI and self host Python web applications.

1. Push this repo to GitHub
2. Connect your VPS in Server Compass
3. Point Server Compass at the repo - it detects the Dockerfile automatically
4. Set your environment variables in the Server Compass dashboard
5. Deploy

Server Compass handles TLS, reverse proxying, zero-downtime restarts, and log streaming so you can focus on your application.

---

Keywords: self host FastAPI, deploy FastAPI to VPS, install FastAPI, FastAPI docker deployment, self-hosted Python web app
