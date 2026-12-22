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
- **Base de données**: PostgreSQL 15 + PostGIS (spatial)
- **Cache**: Redis 7
- **MQTT Broker**: Mosquitto
- **ML**: Scikit-learn, XGBoost, TensorFlow
- **Chatbot**: LangChain + OpenAI
- **Auth**: JWT + OAuth2

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **UI Library**: shadcn/ui + Tailwind CSS
- **Maps**: Mapbox GL JS / Leaflet
- **Charts**: Recharts
- **State**: Zustand
- **Forms**: React Hook Form + Zod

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

# Lancer avec Docker (recommandé)
docker-compose up -d

# Ou développement local
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## 🔧 Configuration

### Variables d'environnement

Créer `.env` à la racine:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/forest_monitor
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# MQTT
MQTT_BROKER_URL=mqtt://localhost:1883
MQTT_USERNAME=mqtt_user
MQTT_PASSWORD=mqtt_password

# OpenAI (Chatbot)
OPENAI_API_KEY=your-openai-key

# Mapbox (Maps)
NEXT_PUBLIC_MAPBOX_TOKEN=your-mapbox-token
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
- ✅ Multi-modèles: XGBoost, Random Forest, LSTM
- ✅ AutoML pour optimisation
- ✅ Scores de probabilité par catastrophe
- ✅ Mise à jour automatique

### 4. Module Visualisation
- ✅ Cartes interactives (PostGIS)
- ✅ Heatmaps des risques
- ✅ Graphiques temps réel
- ✅ Scénarios de simulation

### 5. Chatbot Intelligent
- ✅ LangChain + RAG
- ✅ Multi-langue (FR, EN, ES)
- ✅ FAQ environnementale
- ✅ Recommandations personnalisées

### 6. Module Administration
- ✅ Dashboard global
- ✅ Gestion utilisateurs/capteurs
- ✅ Monitoring système
- ✅ Logs et audit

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
docker-compose -f docker-compose.prod.yml up -d
```

### Cloud (AWS/GCP)

Le projet est configuré pour être déployé sur:
- AWS ECS / EKS
- Google Cloud Run
- Azure Container Instances

Voir `docs/deployment.md` pour les détails.

## 📈 Monitoring

- **Backend**: Prometheus + Grafana
- **Logs**: ELK Stack ou CloudWatch
- **Uptime**: UptimeRobot / Pingdom

## 🔒 Sécurité

- Authentification JWT avec refresh tokens
- Chiffrement des flux IoT (TLS)
- Rate limiting
- CORS configuré
- Input validation (Pydantic/Zod)
- SQL injection prevention (SQLAlchemy)

## 🤝 Contributing

Voir `CONTRIBUTING.md` pour les guidelines.

## 📄 License

MIT License - voir `LICENSE`

## 👥 Équipe

Développé par l'équipe Forest Monitoring

## 📞 Support

Pour toute question: support@forest-monitor.com

---

**Version**: 1.0.0
**Status**: Production Ready ✅
