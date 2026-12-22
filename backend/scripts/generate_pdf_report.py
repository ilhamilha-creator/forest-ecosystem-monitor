"""
Generate the detailed PDF report with screenshots.
Run: venv/Scripts/python.exe scripts/generate_pdf_report.py
Output: docs/RAPPORT_FOREST_MONITOR.pdf
"""
import os

from fpdf import FPDF

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = os.path.join(ROOT, "docs", "screenshots")
OUT = os.path.join(ROOT, "docs", "RAPPORT_FOREST_MONITOR.pdf")
FONT = r"C:\Windows\Fonts\arial.ttf"
FONT_B = r"C:\Windows\Fonts\arialbd.ttf"


class Report(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Arial", "I", 8)
            self.set_text_color(120)
            self.cell(0, 8, "Forest Ecosystem Monitor - Rapport de modernisation", align="R")
            self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def h1(self, text):
        self.set_font("Arial", "B", 18)
        self.set_text_color(20, 90, 40)
        self.multi_cell(0, 10, text)
        self.ln(2)

    def h2(self, text):
        self.set_font("Arial", "B", 13)
        self.set_text_color(30, 30, 30)
        self.ln(4)
        self.multi_cell(0, 8, text)
        self.ln(1)

    def h3(self, text):
        self.set_font("Arial", "B", 11)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 7, text)
        self.ln(1)

    def p(self, text, size=10):
        self.set_font("Arial", "", size)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def bullet(self, text):
        self.set_font("Arial", "", 10)
        self.set_text_color(40, 40, 40)
        x = self.get_x()
        self.cell(6, 5.5, "-")
        self.multi_cell(0, 5.5, " " + text)
        self.set_x(x)

    def shot(self, filename, caption, max_w=170):
        path = os.path.join(SHOTS, filename)
        if not os.path.exists(path):
            self.p(f"[capture manquante: {filename}]")
            return
        self.image(path, w=max_w)
        self.set_font("Arial", "I", 8)
        self.set_text_color(100)
        self.cell(0, 6, caption, align="C")
        self.ln(6)

    def table(self, headers, rows, widths=None):
        self.set_font("Arial", "B", 9)
        self.set_fill_color(230, 240, 230)
        for i, h in enumerate(headers):
            self.cell(widths[i] if widths else 190 / len(headers), 7, h, border=1, fill=True)
        self.ln()
        self.set_font("Arial", "", 9)
        for row in rows:
            for i, cell in enumerate(row):
                self.cell(widths[i] if widths else 190 / len(headers), 6, str(cell)[:60], border=1)
            self.ln()
        self.ln(3)


def build():
    pdf = Report()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_font("Arial", "", FONT)
    pdf.add_font("Arial", "B", FONT_B)
    pdf.add_font("Arial", "I", FONT)

    # ---------- COVER ----------
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Arial", "B", 26)
    pdf.set_text_color(20, 90, 40)
    pdf.cell(0, 14, "Forest Ecosystem Monitor", align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "", 15)
    pdf.set_text_color(60)
    pdf.cell(0, 10, "Rapport de modernisation et d'audit technique", align="C")
    pdf.ln(6)
    pdf.set_font("Arial", "I", 11)
    pdf.cell(0, 8, "D'un squelette non fonctionnel a une application full-stack operationnelle", align="C")
    pdf.ln(30)
    pdf.set_font("Arial", "", 11)
    pdf.set_text_color(80)
    pdf.cell(0, 7, "Date : 22 decembre 2026", align="C")
    pdf.cell(0, 7, "Stack : FastAPI + Next.js 14 + PostgreSQL/SQLite + MQTT + IA (Groq)", align="C")
    pdf.cell(0, 7, "Perimetre : backend, frontend, IoT, ML, chatbot, DevOps", align="C")

    # ---------- 1. RESUME ----------
    pdf.add_page()
    pdf.h1("1. Resume executif")
    pdf.p("Ce rapport detaille l'ensemble des ameliorations realisees sur la plateforme de "
          "surveillance des ecosystemes forestiers. Le projet est passe d'un squelette "
          "non demarrable (erreurs de syntaxe, dependances incompatibles, endpoints vides) "
          "a une application full-stack fonctionnelle, securisee et deployable.")
    pdf.table(
        ["Dimension", "Avant", "Apres"],
        [
            ["Demarrage backend", "Crash au import", "OK - API v1 complete"],
            ["Endpoints metier", "100% stubs", "CRUD reels + prediction + chatbot IA"],
            ["Frontend", "Pages marketing mockees", "Dashboard temps reel, 6 onglets"],
            ["Authentification", "Non testee", "JWT + refresh + RBAC + anti-IDOR"],
            ["Git", "Absent", "16 commits propres"],
            ["Deploiement", "Aucun", "Docker Compose prod + CI GitHub Actions"],
        ],
        widths=[45, 65, 80],
    )
    pdf.h2("Chiffres cles")
    pdf.bullet("9 modules API v1 (auth, users, sensors, predictions, alerts, chatbot, admin, stats, websocket)")
    pdf.bullet("6 onglets dashboard fonctionnels + page administration")
    pdf.bullet("Pipeline IoT MQTT -> DB -> seuils -> alertes -> WebSocket")
    pdf.bullet("Chatbot IA reel (Groq GPT-OSS-120B) avec grounding sur donnees live")
    pdf.bullet("Moteur de prediction regles + registre ML pret pour modeles entraines")
    pdf.bullet("15+ correctifs de securite et de stabilite")

    # ---------- 2. AVANT/APRES ----------
    pdf.add_page()
    pdf.h1("2. Etat initial vs Etat final")
    pdf.p("Le projet a ete audite puis reconstruit module par module. Voici les transformations "
          "majeures realisees.")
    pdf.h2("2.1 Corrections critiques de demarrage")
    for line in [
        "config.py : erreur de syntaxe 'List[str = [' corrigee",
        "Migration complete pydantic v1 -> v2 (pydantic-settings, ConfigDict, from_attributes)",
        "alert.py : import Float manquant + attribut 'metadata' reserve SQLAlchemy renomme",
        "alembic/env.py corrige pour drivers async (asyncpg / aiosqlite)",
        "requirements.txt reecrit : 39 dependances pinées et verifiees",
        "chatbot_service.py reecrit pour LangChain 1.x (ainvoke async, historique borne)",
    ]:
        pdf.bullet(line)

    pdf.h2("2.2 Securite (Phase 1)")
    pdf.table(
        ["Probleme", "Correction"],
        [
            ["Escalade de privileges via role", "Champ retire, role agent force serveur"],
            ["Refresh token accepte comme access", "Verification type JWT + endpoint /refresh"],
            ["WebSocket ouvert, rebroadcast brut", "Auth JWT obligatoire + ping/pong"],
            ["Aucun rate limiting", "slowapi : login 5/min, register 10/min"],
            ["Docs exposees en prod", "Desactivees si DEBUG=false"],
            ["SECRET_KEY par defaut en prod", "Refus de demarrage si production"],
            ["CORS trop restrictif", "Origines dev 3000/3001 + regex localhost"],
        ],
        widths=[80, 110],
    )

    # ---------- 3. API ----------
    pdf.add_page()
    pdf.h1("3. API metier implementee")
    pdf.p("Tous les endpoints sont reels, pagines, filtres et proteges par role.")
    pdf.h2("Capteurs / IoT")
    for line in [
        "GET /sensors/ : liste paginee + filtres type/actif/recherche",
        "POST /sensors/ : creation reservee admin/researcher (409 device_id duplique)",
        "GET /sensors/{id}/readings : historique pagine",
    ]:
        pdf.bullet(line)
    pdf.h2("Alertes")
    pdf.bullet("Liste + filtres, creation, transitions d'etat validees (OPEN -> ACK -> RESOLVED)")
    pdf.bullet("Timestamps acknowledged_at / resolved_at automatiques")
    pdf.h2("Administration")
    pdf.bullet("GET /admin/dashboard : statistiques systeme reelles")
    pdf.bullet("GET /admin/system/health : etat DB / Redis / MQTT")
    pdf.bullet("PATCH /users/{id} : role et activation (auto-retrogradation bloquee)")
    pdf.h2("Predictions")
    pdf.bullet("POST /predictions/predict : moteur de regles + modele ML si disponible")
    pdf.bullet("GET /predictions/ : liste persistee filtrable")
    pdf.h2("Chatbot")
    pdf.bullet("POST /chatbot/chat : IA multi-provider avec grounding donnees live")
    pdf.bullet("GET /chatbot/history/{id} : historique DB, anti-IDOR (403)")

    # ---------- 4. IoT ----------
    pdf.add_page()
    pdf.h1("4. Pipeline IoT temps reel")
    pdf.p("Le pipeline complet a ete implemente et teste :")
    pdf.bullet("Client MQTT paho-mqtt 2.x : connexion non-bloquante, auto-reconnect, VERSION2")
    pdf.bullet("Ingestion : parsing payload -> upsert capteur (auto-provisioning) -> SensorReading")
    pdf.bullet("Moteur de seuils : temperature, humidite, fumee -> creation d'alerte dedupliquee")
    pdf.bullet("WebSocket manager partage : broadcast sensor_reading / alert / prediction")
    pdf.bullet("Test verifie : messages MQTT simules -> 4 readings + 1 alerte (dedup OK)")

    # ---------- 5. ML ----------
    pdf.h1("5. Predictions et Machine Learning")
    pdf.h2("Moteur de regles v1 (actif)")
    pdf.p("6 types de desastre scores par formules ponderees sur les dernieres lectures : "
          "wildfire, drought, deforestation, flood, storm, pest_outbreak. "
          "Chaque prediction est persistee avec probabilite, severite, confiance, "
          "features utilisees et recommandation.")
    pdf.h2("Registre ML (pret)")
    pdf.bullet("app/ml/prediction_service.py : charge models/<type>.joblib si presents")
    pdf.bullet("scripts/train_model.py : datasets depuis sensor_readings + labels alerts")
    pdf.bullet("RandomForest par type, validation croisee, metriques -> table model_metrics")
    pdf.bullet("sklearn en import lazy : l'app fonctionne meme si la DLL est bloquee")

    # ---------- 6. CHATBOT ----------
    pdf.add_page()
    pdf.h1("6. Chatbot IA conversationnel")
    pdf.h2("Multi-provider LLM")
    pdf.table(
        ["Provider", "Modele par defaut", "Cout"],
        [
            ["Groq (configure)", "openai/gpt-oss-120b", "Gratuit"],
            ["OpenAI", "gpt-4-turbo-preview", "Payant"],
            ["xAI", "grok-beta", "Payant"],
            ["Gemini", "gemini-1.5-flash", "Gratuit tier"],
            ["Ollama", "llama3.1", "Local gratuit"],
        ],
        widths=[35, 80, 75],
    )
    pdf.h2("Capacites")
    for line in [
        "Persistance DB : chat_conversations + chat_messages (migration Alembic)",
        "Anti-IDOR : conversation liee au user_id, 403 sinon (teste)",
        "Grounding : capteurs actifs, mesures, alertes ouvertes, risques predits injectes",
        "Reponses multilingues fr/en/es, historique borne a 50 messages",
        "Fallback hors-ligne par mots-cles si aucune cle API",
        "Reponses IA reelles verifiees (analyse capteurs + risques + recommandations)",
    ]:
        pdf.bullet(line)

    # ---------- 7. FRONTEND ----------
    pdf.add_page()
    pdf.h1("7. Ecrans frontend - transformations")
    pdf.p("Toutes les captures ci-dessous sont reelles, prises sur l'application en fonctionnement.")

    pdf.shot("01_landing.png", "Page d'accueil publique")
    pdf.shot("02_login.png", "Page de connexion - branchee sur la vraie API JWT")
    pdf.shot("03_register.png", "Inscription - role agent force cote serveur")

    pdf.add_page()
    pdf.h1("7.1 Dashboard temps reel")
    pdf.shot("04_dashboard_overview.png", "Vue d'ensemble : 4 KPI reels + alertes recentes")
    pdf.shot("05_dashboard_sensors.png", "Capteurs : table reelle (type, batterie, statut)")
    pdf.shot("06_dashboard_predictions.png", "Predictions : cartes de risque + bouton analyse")
    pdf.shot("07_dashboard_alertes.png", "Alertes : liste reelle avec niveau et statut")

    pdf.add_page()
    pdf.h1("7.2 Carte et Chatbot")
    pdf.shot("08_dashboard_carte.png", "Carte Leaflet/OpenStreetMap : marqueurs par type de capteur")
    pdf.shot("09_dashboard_chatbot.png", "Chatbot IA : conversation reelle avec donnees live")

    pdf.add_page()
    pdf.h1("7.3 Administration (admin uniquement)")
    pdf.shot("10_admin_overview.png", "Vue d'ensemble admin : statistiques systeme")
    pdf.shot("11_admin_users.png", "Gestion utilisateurs : roles, activation")
    pdf.shot("12_admin_health.png", "Sante systeme : DB / Redis / MQTT")

    pdf.h2("Fonctionnalites transverses")
    for line in [
        "WebSocket authentifie : badge Live/Hors ligne, rechargement auto sur alerte",
        "Refresh token silencieux sur 401 (intercepteur axios)",
        "Middleware Next.js : protection /dashboard et /admin",
        "Navigation conditionnelle : lien Administration visible si role=admin",
    ]:
        pdf.bullet(line)

    # ---------- 8. ARCHITECTURE ----------
    pdf.add_page()
    pdf.h1("8. Architecture livree")
    pdf.p("Backend restructure en architecture senior :")
    pdf.set_font("Courier", "", 8)
    pdf.set_text_color(30, 30, 30)
    pdf.multi_cell(0, 4.5,
        "backend/app/\n"
        "  api/v1/endpoints/  auth users sensors predictions alerts chatbot admin stats websocket\n"
        "  api/deps.py        get_db, get_current_user, require_roles (RBAC)\n"
        "  core/              config, database, security, limiter, ws manager\n"
        "  models/            user, sensor, prediction, alert, chatbot\n"
        "  schemas/           validation Pydantic v2\n"
        "  repositories/      data access layer\n"
        "  services/          sensor, alert, user, prediction, ingestion\n"
        "  ml/                registre modeles sklearn (lazy import)\n"
        "  iot/               client MQTT paho 2.x\n"
        "  chatbot/           service LangChain multi-provider\n")
    pdf.set_font("Arial", "", 10)
    pdf.ln(3)

    # ---------- 9. DEVOPS ----------
    pdf.h1("9. DevOps et Production")
    for line in [
        "docker-compose.prod.yml : postgres+PostGIS, redis, mosquitto, backend, frontend",
        "Dockerfiles corriges : backend non-root + healthcheck, frontend standalone",
        ".env.prod.example : template secrets production",
        "CI GitHub Actions : backend import-check + pytest, frontend tsc + build",
        "start.bat : lanceur dev Windows",
        "AGENTS.md : documentation architecture a jour",
    ]:
        pdf.bullet(line)

    # ---------- 10. TESTS ----------
    pdf.add_page()
    pdf.h1("10. Tests et verifications effectues")
    pdf.table(
        ["Test", "Resultat"],
        [
            ["register avec role=admin", "422 rejete"],
            ["refresh token comme access", "401 rejete"],
            ["POST capteur en agent", "403 RBAC"],
            ["Transition alerte invalide", "409"],
            ["IDOR chatbot (user B -> conv A)", "403"],
            ["Ingestion MQTT simulee", "readings + alerte dedupliquee"],
            ["Chatbot Groq reel", "reponse IA fondee sur donnees live"],
            ["tsc --noEmit frontend", "0 erreur"],
            ["Import app.main", "OK"],
        ],
        widths=[100, 90],
    )

    # ---------- 11. RESTANT ----------
    pdf.h1("11. Points restants (transparence)")
    pdf.table(
        ["Item", "Statut", "Impact"],
        [
            ["sklearn sur machine locale", "DLL bloquee (Windows App Control)", "ML s'entraine en CI/Docker"],
            ["conftest.py tests", "hardcode Postgres", "Suite pytest a migrer SQLite"],
            ["Redis / MQTT en dev", "non lances", "Health degraded, app OK"],
            ["Refresh token rotation", "partiel", "Pas de blacklist Redis"],
            ["PostGIS / JSONB", "planifie", "lat/lon en Float pour l'instant"],
            ["Observabilite", "planifie", "Pas de /metrics ni Sentry"],
            ["Hydratation auth au reload", "bug detecte", "Refresh page -> redirect login"],
        ],
        widths=[55, 70, 65],
    )

    # ---------- 12. VERDICT ----------
    pdf.add_page()
    pdf.h1("12. Verdict")
    pdf.p("Le projet est passe d'un squelette non fonctionnel a une application "
          "full-stack operationnelle et deployable :")
    pdf.bullet("Backend API v1 complet : 9 modules, RBAC, pagination, validation")
    pdf.bullet("Pipeline IoT MQTT -> DB -> alertes -> WebSocket temps reel")
    pdf.bullet("6 ecrans frontend fonctionnels : carte interactive + chatbot IA")
    pdf.bullet("Page admin complete : stats + sante systeme + gestion utilisateurs")
    pdf.bullet("Stack production Docker + CI + documentation")
    pdf.ln(4)
    pdf.set_font("Arial", "B", 12)
    pdf.set_text_color(20, 90, 40)
    pdf.cell(0, 10, "Pret pour un deploiement MVP (Railway / Render / VPS + Docker).")

    pdf.output(OUT)
    print(f"PDF generated: {OUT}")


if __name__ == "__main__":
    build()
