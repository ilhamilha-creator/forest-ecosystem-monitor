# Forest Ecosystem Monitoring Platform

🌲 **Plateforme intelligente de surveillance forestière avec IA et IoT**

## 📋 Vue d'ensemble

Plateforme enterprise-grade pour la modélisation numérique des écosystèmes forestiers, la surveillance en temps réel via IoT, et la prédiction des risques environnementaux (incendies, sécheresses, déforestation) par intelligence artificielle.

## 🏗️ Architecture

```
forest-ecosystem-monitor/
├── backend/                 # FastAPI + Python
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Configuration, sécurité
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   ├── ml/             # Machine Learning
│   │   ├── iot/            # IoT/MQTT
│   │   ├── chatbot/        # Chatbot LangChain
│   │   └── utils/          # Utilities
│   ├── tests/              # Tests
│   └── alembic/            # DB migrations
├── frontend/               # Next.js 14 + TypeScript
│   ├── app/
│   │   ├── components/     # React components
│   │   ├── lib/            # Utilities
│   │   ├── hooks/          # Custom hooks
│   │   └── types/          # TypeScript types
│   └── public/
├── docker/                 # Docker configs
└── docs/                   # Documentation
```

## 🚀 Stack Technologique

### Backend
- **Framework**: FastAPI (Python 3.11+)
- **Base de données**: PostgreSQL 15 + PostGIS (SQLite en dev local)
- **Cache**: Redis 7
- **MQTT Broker**: Mosquitto
- **ML**: Scikit-learn RandomForest (par type de désastre) + moteur de règles
- **Chatbot**: LangChain + LLM multi-provider (OpenAI, Grok/xAI, Groq, Gemini, Ollama)
- **Auth**: JWT + refresh tokens, RBAC (admin/researcher/agent)
- **Cartes**: Leaflet + OpenStreetMap (sans token)

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **UI Library**: Tailwind CSS + composants custom
- **Maps**: Leaflet + OpenStreetMap
- **State**: Zustand
- **Temps réel**: WebSocket (useSensorUpdates)

### Infrastructure
- **Containerization**: Docker + Docker Compose
- **CI/CD**: GitHub Actions
- **Cloud Ready**: AWS / GCP compatible

## 📦 Installation

### Prérequis
- Docker & Docker Compose
- Node.js 18+ (pour développement frontend)
- Python 3.11+ (pour développement backend)

### Démarrage rapide

```bash
# Cloner le repository
git clone <repository-url>
cd forest-ecosystem-monitor

# Lancer avec Docker (production stack)
cp .env.prod.example .env.prod   # remplir les secrets
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d

# Ou développement local : double-cliquer start.bat (backend :8000 + frontend :3001)
# Backend (SQLite dev.db par défaut - aucune DB externe requise)
cd backend
python -m venv venv
venv\Scripts\activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev -- -p 3001
```

Comptes de démo : `admin` / `AdminPass123!` (seed via `backend/scripts/seed_dev.py`)

## 🔧 Configuration

### Variables d'environnement

Créer `.env` à la racine:

```env
# Database - SQLite par défaut en dev (backend/dev.db)
# Décommenter pour PostgreSQL:
# DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/forest_monitor
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key            # ouvrir rand -hex 32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# MQTT
MQTT_BROKER_URL=mqtt://localhost:1883

# LLM Chatbot - le premier provider configuré est utilisé
# (priorité: OPENAI > XAI > GROQ > GEMINI > OLLAMA, ou LLM_PROVIDER=groq)
GROQ_API_KEY=gsk_...                  # gratuit: console.groq.com
GROQ_MODEL=openai/gpt-oss-120b
# OPENAI_API_KEY=sk-...
# XAI_API_KEY=xai-...
# GEMINI_API_KEY=AIza...
# OLLAMA_BASE_URL=http://localhost:11434  # 100% local, sans clé

# Cartes: Leaflet + OpenStreetMap - aucun token requis
```

## 🎯 Fonctionnalités

### 1. Module Utilisateur
- ✅ Authentification JWT multi-rôles (admin, chercheur, agent)
- ✅ Gestion de profil et historique
- ✅ Permissions RBAC

### 2. Module IoT
- ✅ Réception temps réel via MQTT
- ✅ Capteurs: température, humidité, gaz, mouvement
- ✅ Alertes seuils critiques
- ✅ WebSocket pour live updates

### 3. Module Prédiction IA
- ✅ RandomForest par type de désastre (entraîné via `scripts/train_model.py`)
- ✅ Moteur de règles de fallback (`rules_v1`) toujours disponible
- ✅ Scores de probabilité + sévérité + confiance, persistés en DB
- ✅ Broadcast WebSocket à chaque prédiction

### 4. Module Visualisation
- ✅ Carte interactive Leaflet/OpenStreetMap (marqueurs par type de capteur)
- ✅ Dashboard 6 onglets : Vue d'ensemble, Capteurs, Prédictions, Alertes, Carte, Chatbot
- ✅ KPIs temps réel + badge Live WebSocket
- ✅ Page `/admin` : stats, santé système, gestion utilisateurs (admin uniquement)

### 5. Chatbot Intelligent
- ✅ Vraie IA via LLM (Groq configuré par défaut - gratuit)
- ✅ Conversations persistées en DB + anti-IDOR
- ✅ Réponses fondées sur les données live (capteurs, alertes, risques)
- ✅ Multi-langue (FR, EN, ES) + fallback hors-ligne par mots-clés

### 6. Module Administration
- ✅ Dashboard stats global (`/admin/dashboard`)
- ✅ Santé système : DB, Redis, MQTT (`/admin/system/health`)
- ✅ Gestion utilisateurs : rôles, activation/désactivation

## 🧪 Tests

```bash
# Backend tests
cd backend
pytest -v

# Frontend tests
cd frontend
npm test
```

## 📊 API Documentation

Une fois démarré, accéder à:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🚢 Déploiement

### Docker Production

```bash
cp .env.prod.example .env.prod   # remplir les secrets
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d
```

Stack : PostgreSQL+PostGIS, Redis, Mosquitto, backend (gunicorn+uvicorn), frontend (Next.js standalone). CI GitHub Actions : `.github/workflows/ci.yml`.

## 📊 Screenshots

Voir `docs/screenshots/` — 12 captures réelles de l'application (landing, auth, dashboard, carte, chatbot, admin).

## 🔒 Sécurité

- Authentification JWT avec refresh tokens
- Chiffrement des flux IoT (TLS)
- Rate limiting
- CORS configuré
- Input validation (Pydantic/Zod)
- SQL injection prevention (SQLAlchemy)

## 🤝 Contributing

Issues et PRs bienvenus sur GitHub. Voir `AGENTS.md` pour le guide technique complet.

## 📄 License

MIT License - voir `LICENSE`

## 👥 Équipe

Développé par l'équipe Forest Monitoring

## 📞 Support

Pour toute question: support@forest-monitor.com

---

**Version**: 1.0.0
**Status**: Production Ready ✅
