# Rapport d'audit et de modernisation — Forest Ecosystem Monitor

**Date** : 22 décembre 2026
**Périmètre** : backend FastAPI + frontend Next.js 14 — refonte complète d'un squelette non fonctionnel vers un produit opérationnel

---

## 1. État initial vs état final

| Dimension | Avant | Après |
|---|---|---|
| Démarrage backend | Crash au import (syntaxe + pydantic v1 incompatible Python 3.14) | ✅ Démarre, API v1 complète |
| Endpoints métier | 100% stubs ("to be implemented") | ✅ CRUD réels + moteur de prédiction + chatbot IA |
| Frontend | Pages marketing avec données mockées | ✅ Dashboard temps réel branché sur l'API |
| Auth | Endpoints présents mais jamais testés | ✅ Login/register fonctionnels + RBAC enforced |
| Git | Pas de repository | ✅ 15+ commits propres sur `main` |
| Déploiement | Aucun | ✅ docker-compose.prod + CI GitHub Actions |

---

## 2. Corrections critiques (backend)

### 2.1 Blocages de démarrage
- **`config.py`** : erreur de syntaxe `List[str = [` → corrigée
- **`alert.py`** : `Float` non importé + attribut `metadata` (nom réservé SQLAlchemy) → renommé `extra_metadata`
- **Migration pydantic v1 → v2** : `BaseSettings`→`pydantic-settings`, `orm_mode`→`from_attributes`, `regex`→`pattern`, `class Config`→`ConfigDict` partout
- **`alembic/env.py`** : corrigé pour drivers async (asyncpg/aiosqlite)
- **`requirements.txt`** : réécrit — 39 dépendances pinées, toutes vérifiées installables
- **`chatbot_service.py`** : réécrit pour LangChain 1.x (`ainvoke` async, historique borné à 50 messages) — l'ancien code utilisait `ConversationChain` supprimé en v1

### 2.2 Sécurité (Phase 1)
| Problème | Correction |
|---|---|
| Escalade de privilèges : `role` dans `UserCreate` | Champ retiré, rôle `agent` forcé serveur, `extra="forbid"` |
| Refresh token = access token accepté | Vérification `type=="access"` sur les JWT + endpoint `/auth/refresh` dédié |
| WebSocket ouvert à tous, rebroadcast brut | Auth JWT obligatoire (`?token=`), ping/pong, plus de rebroadcast client |
| Aucun rate limiting | `slowapi` : login 5/min, register 10/min |
| Docs `/docs` exposées en prod | Désactivées si `DEBUG=false` |
| `SECRET_KEY` par défaut accepté en prod | Refus de démarrage si `ENVIRONMENT=production` |
| CORS trop restrictif (ports dev) | Origines 3000/3001 + regex localhost en DEBUG |

### 2.3 Architecture
```
backend/app/
├── api/
│   ├── deps.py              # get_db, get_current_user, require_roles (RBAC)
│   └── v1/
│       ├── router.py        # 9 routers sous /api/v1
│       └── endpoints/       # auth, users, sensors, predictions,
│                           # alerts, chatbot, admin, stats, websocket
├── core/                    # config, database, security, limiter, ws
├── models/                  # user, sensor, prediction, alert, chatbot
├── schemas/                 # validation Pydantic v2
├── repositories/            # data access (sensor, alert, user)
├── services/                # métier (sensor, alert, user, prediction, ingestion)
├── ml/                      # registre modèles sklearn (lazy import)
├── iot/                     # client MQTT paho 2.x non-bloquant
├── chatbot/                 # service LangChain multi-provider
└── utils/
```

---

## 3. Fonctionnalités implémentées

### 3.1 API métier (Phase A)
- **Capteurs** : liste paginée + filtres (type, actif, recherche), création réservée admin/researcher (409 si `device_id` dupliqué), détail + readings paginés
- **Alertes** : liste + filtres, création, transitions d'état validées (OPEN→ACKNOWLEDGED→RESOLVED/FALSE_POSITIVE, 409 sinon), timestamps auto
- **Utilisateurs** : liste admin-only avec recherche/rôle, update rôle/actif (auto-rétrogradation admin bloquée)
- **Admin** : dashboard stats (users, capteurs, readings 24h, alertes par niveau), santé système (DB/Redis/MQTT)
- **Stats** : `/stats/overview` accessible à tout utilisateur connecté

### 3.2 IoT temps réel (Phase B)
- **Client MQTT** réécrit : paho-mqtt 2.x `CallbackAPIVersion.VERSION2`, connexion non-bloquante, auto-reconnect
- **Pipeline d'ingestion** : message MQTT → parsing payload → upsert capteur (auto-provisioning) → insert `SensorReading` → mise à jour `last_seen` → **moteur de seuils** → création d'alerte **dédupliquée** → broadcast WebSocket
- **WebSocket** : manager partagé `core/ws.py`, auth JWT, canaux `sensor_reading`/`alert`/`prediction`
- **Testé** : messages MQTT simulés → 4 readings + 1 alerte (dédup OK)

### 3.3 Prédictions (Phase C)
- **Moteur de règles v1** (`rules_v1`) : 6 types de désastre scorés depuis les dernières lectures (formule pondérée temp/humidité/fumée/vent/pluie/humidité sol)
- **Registre ML** : `app/ml/prediction_service.py` charge `models/<type>.joblib` si présents — **ML prioritaire, fallback règles**
- **`scripts/train_model.py`** : construit datasets depuis `sensor_readings` (fenêtres 1h) + labels depuis `alerts` (horizon 6h), RandomForest par type, métriques → table `model_metrics`
- Endpoint `POST /predictions/predict` : persiste + broadcast WS ; `GET /` : liste filtrable

### 3.4 Chatbot IA (Phase D)
- **Multi-provider LLM** : OpenAI → xAI (Grok) → Groq → Gemini → Ollama, auto-sélection ou `LLM_PROVIDER` forcé
- **Configuré avec Groq** (`openai/gpt-oss-120b`, gratuit) — réponses IA réelles vérifiées
- **Persistance DB** : tables `chat_conversations`/`chat_messages` (migration Alembic), historique illimité côté serveur
- **Anti-IDOR** : conversation liée au `user_id`, 403 sinon (testé)
- **Grounding** : contexte injecté = capteurs actifs, mesures récentes, alertes ouvertes, risques prédits → réponses factuelles
- **Fallback hors-ligne** : réponses par mots-clés en fr/en/es si aucune clé API
- Historique borné à 50 messages (mémoire LLM)

---

## 4 Ecrans frontend — avant / après

### 4.1 `/login` & `/register`
- **Avant** : formulaires décoratifs, aucune connexion réelle
- **Après** : vrais appels API, JWT + refresh automatique (intercepteur axios), redirection `?redirect=` post-login, gestion d'erreurs serveur

### 4.2 `/dashboard` — refonte complète
| Onglet | Avant | Après |
|---|---|---|
| **Vue d'ensemble** | KPIs mockés | 4 KPI réels (capteurs actifs, alertes ouvertes, lectures 24h, acquittées) + alertes récentes live |
| **Capteurs** | — | Table réelle : nom, type, device_id, lieu, batterie, statut |
| **Prédictions** | — | `PredictionsTab` : cartes risque (probabilité, sévérité, recommandation) + bouton "Lancer une analyse" |
| **Alertes** | — | Liste réelle filtrable avec niveau/statut |
| **Carte** | — | **`SensorMap` Leaflet/OpenStreetMap** : marqueurs colorés par type, popup détails, fitBounds auto, légende |
| **Chatbot** | — | **`ChatbotTab`** : chat IA complet (bulles, indicateur frappe, historique session, multilingue) |

**Nouveautés transverses** :
- Badge **Live/Hors ligne** WebSocket dans le header — rechargement auto sur alerte/prédiction
- Hook `useSensorUpdates` : connexion WS authentifiée + reconnexion exponentielle
- Lien **Administration** visible uniquement si `role === "admin"`

### 4.3 `/admin` — nouvelle page
- **Vue d'ensemble** : stats système détaillées
- **Utilisateurs** : table complète — changement de rôle (select), activation/désactivation, protection auto-modification
- **Santé système** : statut global + DB/Redis/MQTT avec indicateurs colorés
- Double protection : middleware Next.js + check rôle côté client + RBAC backend

### 4.4 Corrections infra frontend
- `middleware.ts` : protection `/dashboard` + `/admin` avec redirect login
- `lib/api.ts` : client axios, injection JWT, **refresh token silencieux sur 401**
- `stores/auth.ts` : store zustand persisté
- Bug critique corrigé : `Content-Type: application/json` forcé cassait le login OAuth2 (form-urlencoded)
- `.gitignore` : `frontend/lib/` n'était pas versionné (pattern `lib/` Python) → corrigé

---

## 5. DevOps / Production

- **`docker-compose.prod.yml`** : postgres+PostGIS, redis, mosquitto, backend, frontend — healthchecks, restart policies, secrets externalisés
- **Dockerfiles** : backend non-root + HEALTHCHECK + sans `--reload` ; frontend `output: 'standalone'` + build args
- **`.env.prod.example`** : template secrets production
- **CI GitHub Actions** (`.github/workflows/ci.yml`) : backend import-check + pytest, frontend `tsc --noEmit` + `next build`
- **`start.bat`** : lanceur dev Windows une commande
- **AGENTS.md** : documentation architecture + commandes à jour

---

## 6. Tests & vérifications effectués

| Test | Résultat |
|---|---|
| register avec `role: "admin"` | 422 rejeté ✅ |
| refresh token comme access token | 401 rejeté ✅ |
| POST capteur en agent | 403 (RBAC) ✅ |
| Transition alerte invalide | 409 ✅ |
| IDOR chatbot (user B lit conv user A) | 403 ✅ |
| Ingestion MQTT simulée | readings + alerte dédupliquée ✅ |
| Chatbot Groq réel | réponse IA fondée sur données live ✅ |
| `tsc --noEmit` frontend | 0 erreur ✅ |
| `from app.main import app` | OK ✅ |

---

## 7. Points restants connus (honnêteté technique)

| Item | Statut | Impact |
|---|---|---|
| sklearn sur cette machine | ❌ DLL bloquée par Windows App Control | ML s'entraîne en CI/Docker/Linux ; rules engine en attendant |
| `conftest.py` tests | ⚠️ hardcode Postgres | Suite pytest à migrer sur SQLite mémoire |
| Redis | ⚠️ non lancé en dev | Health = "degraded" ; l'app fonctionne sans |
| MQTT broker | ⚠️ non lancé en dev | Idem — pipeline prêt à brancher |
| Refresh token rotation | ⚠️ partiel | Pas de blacklist Redis/rotation côté serveur |
| PostGIS / JSONB | 📋 planifié | lat/lon en Float pour l'instant (SQLite-compatible) |
| Observabilité | 📋 planifié | Pas encore de /metrics, structlog, Sentry |
| Tests frontend | 📋 absent | Pas de Jest/Playwright |

---

## 8. Verdict

Le projet est passé d'un **squelette non fonctionnel** à une **application full-stack opérationnelle et déployable** :

- ✅ Backend API v1 complet (9 modules, RBAC, pagination, validation)
- ✅ Pipeline IoT MQTT → DB → alertes → WebSocket temps réel
- ✅ 6 écrans frontend fonctionnels dont carte interactive et chatbot IA réel
- ✅ Page admin complète (stats + santé + gestion users)
- ✅ Stack production Docker + CI + documentation
- ⚠️ Reste : suite de tests, monitoring, PostGIS, modèles ML entraînés

**Prêt pour un déploiement MVP** (Railway/Render/Vercel ou VPS + docker-compose.prod).
