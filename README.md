# Code Challenge: Vue + FastAPI + Postgres (Docker, Hot Reload)

- Frontend: **Vue 3 + Vite** with HMR
- Backend: **FastAPI** (Python 3.11) + SQLAlchemy
- DB: **PostgreSQL 15**, pre‑populated via `db/init.sql`
- Orchestration: **docker-compose**
- Hot reload: Vite (frontend) & Uvicorn `--reload` (backend)

## Getting Started

### 1) Prereqs
- Docker & docker-compose

### 2) Start services
```bash
docker compose up --build
```
- DB: `localhost:5432` (user `appuser`, pass `apppass`, db `appdb`)
- API: http://localhost:8000
- UI: http://localhost:5173

Both **frontend** and **backend** mount your local source for hot reload. Edit files and refresh the UI.
