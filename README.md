# API Development & Deployment (Data Scientist)

A hands-on learning repository covering production API development and deployment for Data Scientists — from Git and FastAPI basics to Docker, CI/CD, and load balancing.

## Repository Structure

| Path | Description |
|---|---|
| `API_LEARNING_ROADMAP.md` | 15-step learning roadmap with status tracker and notes |
| `GEMINI.md` | Project guidelines and coding conventions for Antigravity |
| `.agents/skills/api-roadmap-tracker/SKILL.md` | Custom skill to update roadmap progress |

## Tech Stack

- **API Framework:** FastAPI + Pydantic
- **Database:** SQLAlchemy / PostgreSQL (with Alembic migrations)
- **Auth:** OAuth2 + JWT (Access & Refresh tokens)
- **Testing:** `pytest` + FastAPI `TestClient`
- **Containers & Deploy:** Docker, Docker Compose, GitHub Actions, Nginx

## Learning Path

1. **Foundations** — Git
2. **Core API** — FastAPI, Pydantic, Sync/Async (`async`/`await`), Logging & Error Handling
3. **Config & Data** — `.env` / Secrets, Database Connections
4. **Security** — Authentication, JWT (Access & Refresh Tokens)
5. **Integration & ML** — Frontend + CORS, Model Serving (`lifespan`)
6. **Quality & Ops** — Testing, Docker, CI/CD, Load Balancer

See [`API_LEARNING_ROADMAP.md`](./API_LEARNING_ROADMAP.md) for full details and progress.

## Quick Start

```bash
git clone https://github.com/MlvPrasadOfficial/API.git
cd API
```

## Notes

- Keep secrets in `.env` (never commit them).
- Keep large ML model binaries out of Git using `.gitignore`.
