# Forest Ecosystem Monitor - Project Guide

## Project Overview

Enterprise-grade platform for forest ecosystem monitoring with AI and IoT integration.

**Tech Stack:**
- Backend: FastAPI (Python 3.11+)
- Frontend: Next.js 14 + TypeScript + shadcn/ui
- Database: PostgreSQL 15 + PostGIS + Redis (SQLite for local dev)
- ML: Scikit-learn (RandomForest per disaster type) + rule-based fallback
- IoT: MQTT (Mosquitto)
- Chatbot: LangChain + multi-provider LLM (OpenAI / xAI Grok / Groq / Gemini / Ollama)
- Infrastructure: Docker + Docker Compose

## Quick Start Commands

### Development

```bash
# Backend (SQLite dev.db by default - no external DB needed)
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev -- -p 3001         # port 3001 (3000 may be occupied)

# Database Migrations
cd backend
alembic upgrade head

# All services (production stack)
cp .env.prod.example .env.prod   # fill in secrets
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d

# Or simply double-click start.bat at repo root for local dev
```

### Testing

```bash
# Backend tests
cd backend
pytest -v
pytest tests/test_auth.py -v

# Frontend tests
cd frontend
npm test
```

### Production

```bash
cp .env.prod.example .env.prod   # fill in secrets
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d
```

### ML Training

```bash
cd backend
python scripts/train_model.py   # trains per-disaster RandomForest -> models/*.joblib
```

## Project Structure

```
forest-ecosystem-monitor/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── deps.py          # Shared dependencies (DB session, auth, Redis)
│   │   │   └── v1/
│   │   │       ├── router.py    # Aggregates all v1 routers under /api/v1
│   │   │       └── endpoints/   # Route handlers (auth, sensors, predictions, ...)
│   │   ├── core/                # Config (pydantic-settings), database, security
│   │   ├── models/              # SQLAlchemy ORM models
│   │   ├── schemas/             # Pydantic v2 validation schemas
│   │   ├── repositories/        # Data access layer
│   │   ├── services/            # Business logic services
│   │   ├── ml/                  # Machine learning services
│   │   ├── iot/                 # MQTT client & IoT handlers
│   │   ├── chatbot/             # LangChain chatbot
│   │   └── utils/               # Helper functions
│   ├── tests/                   # Pytest tests
│   ├── alembic/                 # DB migrations
│   └── requirements.txt
├── frontend/
│   ├── app/                     # Next.js App Router pages
│   ├── components/ui/           # shadcn/ui components
│   ├── lib/api.ts               # Axios client + JWT interceptors
│   ├── stores/                  # Zustand stores (auth, ...)
│   ├── hooks/                   # Custom React hooks
│   ├── types/                   # TypeScript types
│   └── middleware.ts            # Route protection
├── docker/                      # Docker configurations
├── docs/                        # Documentation
└── .env.example                 # Environment variables template
```

## Key Architecture Decisions

### Why FastAPI?
- Async support for high performance
- Automatic API documentation (Swagger/ReDoc)
- Pydantic for data validation
- Type hints for better code quality

### Why Next.js 14?
- App Router for modern React patterns
- Server-side rendering for SEO
- Built-in optimization
- TypeScript support

### Why PostgreSQL + PostGIS?
- Robust relational database
- PostGIS for spatial data (maps, GPS coordinates)
- ACID compliance
- Strong ecosystem

### Why Redis?
- Fast caching layer
- Session storage
- Real-time data
- Pub/Sub for WebSocket

### Why MQTT?
- Lightweight protocol for IoT
- Pub/Sub model perfect for sensors
- Low bandwidth usage
- Industry standard

## Environment Variables

Required in `.env`:

```env
# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/forest_monitor
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=<generate with: openssl rand -hex 32>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# MQTT
MQTT_BROKER_URL=mqtt://localhost:1883
MQTT_USERNAME=mqtt_user
MQTT_PASSWORD=mqtt_password

# LLM provider - first configured key wins (priority: openai > xai > groq > gemini > ollama)
# Or force one with: LLM_PROVIDER=groq
OPENAI_API_KEY=sk-...
XAI_API_KEY=xai-...
GROQ_API_KEY=gsk_...
GEMINI_API_KEY=AIza...
# OLLAMA_BASE_URL=http://localhost:11434   # local, no key needed
GROQ_MODEL=openai/gpt-oss-120b             # free Groq model

# Maps: Leaflet + OpenStreetMap - NO token required
```

## Database Schema

### Main Tables:
- `users` - User accounts with RBAC (admin, researcher, agent)
- `sensors` - IoT device information with PostGIS location
- `sensor_readings` - Time-series sensor data
- `predictions` - ML model predictions
- `model_metrics` - Model performance tracking
- `alerts` - Environmental threat alerts

### Key Relationships:
- Users → Alerts (one-to-many)
- Users → Predictions (one-to-many)
- Sensors → Readings (one-to-many)
- Sensors → Alerts (one-to-many)

## API Endpoints Summary

### Authentication
- POST `/api/v1/auth/register` - Register user
- POST `/api/v1/auth/login` - Login (returns JWT)
- GET `/api/v1/auth/me` - Get current user
- POST `/api/v1/auth/refresh` - Refresh token

### Sensors
- GET `/api/v1/sensors` - List sensors
- POST `/api/v1/sensors` - Create sensor
- GET `/api/v1/sensors/{id}/readings` - Get sensor data

### Predictions
- POST `/api/v1/predictions/predict` - Create prediction
- GET `/api/v1/predictions` - List predictions
- GET `/api/v1/predictions/models/metrics` - Model metrics

### Alerts
- GET `/api/v1/alerts` - List alerts
- POST `/api/v1/alerts` - Create alert
- PATCH `/api/v1/alerts/{id}` - Update alert status

### Chatbot
- POST `/api/v1/chatbot/chat` - Chat with AI
- GET `/api/v1/chatbot/history/{id}` - Get conversation

### Admin
- GET `/api/v1/admin/dashboard` - Dashboard stats (admin only)
- GET `/api/v1/admin/system/health` - System health (admin only)

## ML Models

### Current Models:
1. **Random Forest** (per disaster type) - trained via `scripts/train_model.py` into `models/*.joblib`
2. **Rule engine** (`rules_v1`) - always-available fallback when no model is trained

Future: XGBoost, LSTM time-series forecasting

### Disaster Types:
- Wildfire (incendie)
- Drought (sécheresse)
- Deforestation
- Flood
- Storm
- Pest outbreak

### Training:
Models are trained on historical sensor data. Retrain every 24 hours in production.

## IoT Integration

### MQTT Topics:
- `forest/sensors/{device_id}` - Sensor data
- `forest/sensors/{device_id}/status` - Device status
- `forest/alerts` - Critical alerts

### Sensor Types:
- Temperature
- Humidity
- Smoke/Gas
- Motion
- Soil moisture
- Wind speed
- Rainfall

## WebSocket

Real-time updates on:
- Sensor readings
- New alerts
- Prediction updates

Endpoint: `ws://localhost:8000/api/v1/ws/sensor-updates`

## Frontend Components

### UI Library: shadcn/ui
- Radix UI primitives
- Tailwind CSS styling
- Accessible components

### Key Pages:
- `/` - Landing page
- `/login` - Authentication
- `/register` - Registration
- `/dashboard` - Main dashboard with tabs:
  - Overview
  - Sensors
  - Predictions
  - Alerts
  - Map
  - Chatbot

## Security Best Practices

1. **Authentication**: JWT with refresh tokens
2. **Password Hashing**: bcrypt
3. **Rate Limiting**: 60 requests/minute per user
4. **CORS**: Configured for frontend domain
5. **Input Validation**: Pydantic schemas on all endpoints
6. **SQL Injection**: Prevented by SQLAlchemy ORM
7. **XSS**: React auto-escapes content

## Monitoring

### Health Checks:
- Backend: `GET /health`
- Database: Connection pool monitoring
- Redis: Ping check
- MQTT: Connection status

### Logging:
- Structured logging with JSON format
- Log levels: DEBUG, INFO, WARNING, ERROR
- Log to stdout (Docker captures logs)

## Common Issues & Solutions

### Issue: Database connection fails
**Solution**: Dev uses SQLite (`dev.db`) by default - unset/comment `DATABASE_URL` in `backend/.env`. For Postgres, ensure it's running and `DATABASE_URL` points to it

### Issue: MQTT connection fails
**Solution**: Verify Mosquitto is running, check MQTT_BROKER_URL

### Issue: Chatbot falls back to canned responses
**Solution**: Set any LLM key (`GROQ_API_KEY`, `OPENAI_API_KEY`, ...) in `backend/.env` and restart. Check `/api/v1/admin/system/health`

### Issue: Frontend can't connect to backend
**Solution**: Check NEXT_PUBLIC_API_URL in frontend .env

## Development Workflow

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes
3. Write tests: `pytest` for backend, `npm test` for frontend
4. Run linters: `flake8` (backend), `eslint` (frontend)
5. Commit: `git commit -m "feat: add feature"`
6. Push: `git push origin feature/your-feature`
7. Create PR for review

## Code Style

### Python (Backend):
- Follow PEP 8
- Use type hints
- Docstrings for functions
- Maximum line length: 100
- Pydantic v2 (`pydantic-settings`, `ConfigDict`) — NOT pydantic v1 API

### TypeScript (Frontend):
- ESLint + Prettier
- Functional components
- Custom hooks for logic
- Props interface for components

## Performance Optimization

### Backend:
- Async/await for I/O operations
- Database connection pooling
- Redis caching for frequent queries
- Pagination for list endpoints

### Frontend:
- Next.js image optimization
- React.memo for expensive components
- Code splitting with dynamic imports
- Lazy loading for maps

## Future Enhancements

- [ ] Mobile app (React Native)
- [ ] Advanced anomaly detection
- [ ] Satellite imagery integration
- [ ] Drone control interface
- [ ] Multi-language support (i18n)
- [ ] Advanced analytics dashboard
- [ ] PDF report generation
- [ ] Integration with weather APIs

## Contact

For questions or issues:
- GitHub Issues: <repository-url>/issues
- Email: support@forest-monitor.com
- Documentation: /docs

---

**Last Updated**: 2024-01-09
**Version**: 1.0.0
