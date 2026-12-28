# API Development & Deployment Roadmap (Data Scientist)

| S.No | Phase | Topic | What to Learn | Priority | Status | Notes |
|---:|---|---|---|---|---|---|
| 1 | Foundations | Git | `clone`, `branch`, `commit`, `push`, `pull`, `merge`, PRs, `.gitignore` | High | [x] Done | Guide in `01 GIT/GIT_COMMANDS.md` |
| 2 | Core API | FastAPI Basics | Routes (`GET`, `POST`, `PUT`, `DELETE`), path/query params, Swagger UI (`/docs`) | High | [~] In Progress | Scaffolded in `02 FASTAPI/main.py` |
| 3 | Core API | Pydantic & Validation | Request/response schemas, type hints, validation errors | High | [ ] Not Started | |
| 4 | Core API | Sync vs Async (`async`/`await`) | Event loop, I/O-bound vs CPU-bound, when to use `def` vs `async def` | High | [ ] Not Started | |
| 5 | Core API | Logging & Error Handling | `HTTPException`, custom handlers, structured logging | Medium | [ ] Not Started | |
| 6 | Config | Environment Variables & Secrets | `.env` files, `pydantic-settings`, never hardcode keys | High | [ ] Not Started | |
| 7 | Data | Database Connection | SQLAlchemy / asyncpg, connection pooling, CRUD, migrations (Alembic) | High | [ ] Not Started | |
| 8 | Security | Authentication | Password hashing (`bcrypt`/`passlib`), OAuth2 flow | High | [ ] Not Started | |
| 9 | Security | JWT (Access & Refresh Tokens) | Signing, expiry, access vs refresh flow, protecting routes | High | [ ] Not Started | |
| 10 | Integration | Frontend Integration & CORS | `CORSMiddleware`, JSON contracts, calling APIs from frontend (`fetch`/`axios`) | High | [ ] Not Started | |
| 11 | ML Specific | Model Serving Basics | Load model once at startup (`lifespan`), `/predict` endpoint, batching | High | [ ] Not Started | |
| 12 | Quality | Basic Testing | `pytest`, FastAPI `TestClient`, testing auth & endpoints | Medium | [ ] Not Started | |
| 13 | Containers | Docker (Dockerfile, Image, Container) | Writing `Dockerfile`, building images, running containers, `docker-compose` | High | [ ] Not Started | |
| 14 | Automation | CI/CD | GitHub Actions: auto-test, build image, push & deploy on push | Medium | [ ] Not Started | |
| 15 | Scaling | Load Balancer | Nginx / cloud LB, reverse proxy, multiple workers (`gunicorn` + `uvicorn`) | Medium | [ ] Not Started | |

## Status Legend
- `[ ] Not Started`
- `[~] In Progress`
- `[x] Done`
