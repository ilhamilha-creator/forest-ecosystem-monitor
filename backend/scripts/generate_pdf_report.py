"""
Generate the professional PDF report with screenshots.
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
FONT_I = r"C:\Windows\Fonts\ariali.ttf"

# Palette
GREEN = (22, 101, 52)
GREEN_D = (15, 70, 36)
GREEN_L = (220, 240, 225)
GRAY = (90, 90, 90)
DARK = (30, 30, 30)
WHITE = (255, 255, 255)
ACCENT = (37, 99, 235)


class Report(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_fill_color(*GREEN)
            self.rect(0, 0, 210, 12, "F")
            self.set_xy(10, 2)
            self.set_font("Arial", "B", 8)
            self.set_text_color(*WHITE)
            self.cell(0, 8, "FOREST ECOSYSTEM MONITOR  |  Rapport de modernisation technique", align="L")
            self.set_y(16)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(200)
        self.line(10, self.get_y(), 200, self.get_y())
        self.set_font("Arial", "I", 8)
        self.set_text_color(130)
        self.cell(0, 10, f"Page {self.page_no()} / {{nb}}", align="C")

    # ---------- primitives ----------
    def h1(self, num, title):
        self.set_fill_color(*GREEN)
        self.rect(10, self.get_y(), 4, 9, "F")
        self.set_xy(18, self.get_y())
        self.set_font("Arial", "B", 16)
        self.set_text_color(*GREEN_D)
        self.cell(0, 9, f"{num}.  {title}")
        self.ln(12)
        self.set_draw_color(*GREEN)
        self.set_line_width(0.6)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def h2(self, text):
        self.set_font("Arial", "B", 11.5)
        self.set_text_color(*ACCENT)
        self.ln(2)
        self.multi_cell(0, 6.5, text)
        self.ln(1)

    def p(self, text, size=10):
        self.set_font("Arial", "", size)
        self.set_text_color(DARK)
        self.multi_cell(0, 5.6, text)
        self.ln(1.5)

    def bullet(self, text, bold_prefix=None):
        self.set_font("Arial", "", 10)
        self.set_text_color(DARK)
        x = self.get_x()
        self.set_text_color(*GREEN)
        self.cell(7, 5.6, "\u25aa")
        self.set_text_color(DARK)
        if bold_prefix:
            self.set_font("Arial", "B", 10)
            self.write(5.6, bold_prefix)
            self.set_font("Arial", "", 10)
        self.multi_cell(0, 5.6, text)
        self.set_x(x)

    def kpi(self, label, value, sub, x, y, w=44):
        self.set_xy(x, y)
        self.set_fill_color(*GREEN_L)
        self.set_draw_color(*GREEN)
        self.rect(x, y, w, 20, "DF")
        self.set_xy(x + 2, y + 2)
        self.set_font("Arial", "", 7.5)
        self.set_text_color(GRAY)
        self.cell(w - 4, 4, label.upper(), align="C")
        self.set_xy(x + 2, y + 8)
        self.set_font("Arial", "B", 14)
        self.set_text_color(*GREEN_D)
        self.cell(w - 4, 7, str(value), align="C")
        self.set_xy(x + 2, y + 15.5)
        self.set_font("Arial", "", 7)
        self.set_text_color(GRAY)
        self.cell(w - 4, 4, sub, align="C")

    def shot(self, filename, caption, max_w=175):
        path = os.path.join(SHOTS, filename)
        if not os.path.exists(path):
            self.p(f"[capture manquante: {filename}]")
            return
        # framed screenshot
        self.image(path, w=max_w)
        self.set_font("Arial", "I", 8.5)
        self.set_text_color(GRAY)
        self.cell(0, 6, caption, align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)

    def table(self, headers, rows, widths=None, header_fill=GREEN):
        if widths is None:
            widths = [190 / len(headers)] * len(headers)
        self.set_font("Arial", "B", 9)
        self.set_fill_color(*header_fill)
        self.set_text_color(*WHITE)
        for i, h in enumerate(headers):
            self.cell(widths[i], 8, h, border=0, fill=True, align="C")
        self.ln()
        self.set_draw_color(210)
        self.set_line_width(0.2)
        fill = False
        self.set_font("Arial", "", 9)
        for row in rows:
            if fill:
                self.set_fill_color(245, 250, 245)
            else:
                self.set_fill_color(*WHITE)
            self.set_text_color(DARK)
            max_lines = 1
            for i, cell in enumerate(row):
                txt = str(cell)
                lines = self.multi_cell(widths[i], 5.6, txt, border=0, fill=True, dry_run=True, output="LINES")
                max_lines = max(max_lines, len(lines))
            row_h = max_lines * 5.6 + 1.5
            x0 = self.get_x()
            y0 = self.get_y()
            for i, cell in enumerate(row):
                self.set_xy(x0 + sum(widths[:i]), y0)
                self.rect(x0 + sum(widths[:i]), y0, widths[i], row_h, style="DF" if fill else "D")
                self.set_xy(x0 + sum(widths[:i]) + 1.5, y0 + 1)
                self.multi_cell(widths[i] - 3, 5.6, str(cell), border=0)
            self.set_xy(x0, y0 + row_h)
            fill = not fill
        self.ln(4)

    def section_page(self, num, title, subtitle=""):
        self.add_page()
        self.ln(30)
        self.set_font("Arial", "B", 34)
        self.set_text_color(*GREEN_L)
        self.cell(0, 20, f"{num:02d}", align="C")
        self.ln(15)
        self.set_font("Arial", "B", 22)
        self.set_text_color(*GREEN_D)
        self.cell(0, 12, title, align="C")
        if subtitle:
            self.set_font("Arial", "", 11)
            self.set_text_color(GRAY)
            self.cell(0, 8, subtitle, align="C")
        self.ln(10)


def build():
    pdf = Report()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_font("Arial", "", FONT)
    pdf.add_font("Arial", "B", FONT_B)
    pdf.add_font("Arial", "I", FONT_I)

    # ==================== COVER ====================
    pdf.add_page()
    pdf.set_fill_color(*GREEN_D)
    pdf.rect(0, 0, 210, 297, "F")
    pdf.set_fill_color(*GREEN)
    pdf.rect(0, 200, 210, 97, "F")
    pdf.rect(0, 196, 210, 4, "F")

    pdf.set_xy(0, 60)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(180, 220, 190)
    pdf.cell(0, 8, "RAPPORT TECHNIQUE DE MODERNISATION", align="C")
    pdf.set_xy(0, 75)
    pdf.set_font("Arial", "B", 34)
    pdf.set_text_color(*WHITE)
    pdf.cell(0, 18, "Forest Ecosystem", align="C")
    pdf.set_xy(0, 92)
    pdf.cell(0, 18, "Monitor", align="C")
    pdf.set_xy(0, 115)
    pdf.set_font("Arial", "", 12)
    pdf.set_text_color(200, 220, 205)
    pdf.cell(0, 8, "D'un squelette non fonctionnel", align="C")
    pdf.set_xy(0, 124)
    pdf.cell(0, 8, "a une application full-stack operationnelle", align="C")

    pdf.set_xy(0, 210)
    pdf.set_font("Arial", "", 10)
    pdf.set_text_color(220, 235, 225)
    pdf.cell(0, 7, "Stack : FastAPI - Next.js 14 - PostgreSQL - MQTT - IA (Groq)", align="C")
    pdf.cell(0, 7, "Perimetre : backend, frontend, IoT, ML, chatbot, DevOps", align="C")
    pdf.set_xy(0, 268)
    pdf.set_font("Arial", "I", 9)
    pdf.set_text_color(190, 210, 195)
    pdf.cell(0, 6, "Document confidentiel - 22 decembre 2026", align="C")
    pdf.cell(0, 6, "Version 1.0 - Audit complet", align="C")

    # ==================== SOMMAIRE ====================
    pdf.add_page()
    pdf.h1("SOMMAIRE", "")
    pdf.ln(4)
    sections = [
        ("01", "Resume executif et chiffres cles"),
        ("02", "Etat initial vs etat final"),
        ("03", "Corrections critiques et securite"),
        ("04", "API metier implementee"),
        ("05", "Pipeline IoT temps reel"),
        ("06", "Predictions et Machine Learning"),
        ("07", "Chatbot IA conversationnel"),
        ("08", "Ecrans frontend - captures reelles"),
        ("09", "Architecture logicielle"),
        ("10", "DevOps et deploiement production"),
        ("11", "Tests et verifications"),
        ("12", "Points restants et roadmap"),
        ("13", "Verdict final"),
    ]
    for num, title in sections:
        pdf.set_font("Arial", "B", 12)
        pdf.set_text_color(*GREEN)
        y = pdf.get_y()
        pdf.cell(20, 9, num, align="C")
        pdf.set_font("Arial", "", 11)
        pdf.set_text_color(DARK)
        pdf.cell(0, 9, title)
        pdf.ln()
        pdf.set_draw_color(220)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(2)

    # ==================== 01 RESUME ====================
    pdf.section_page(1, "Resume Executif",
                     "Transformation complete : du prototype cassé au produit deployable")
    pdf.p("La plateforme Forest Ecosystem Monitor a fait l'objet d'un audit integral puis d'une "
          "refonte complete. Le projet initial etait un squelette non demarrable : erreurs de "
          "syntaxe, dependances incompatibles (pydantic v1 vs Python 3.14), endpoints vides, "
          "frontend purement cosmetique. Il est aujourd'hui une application full-stack "
          "fonctionnelle, securisee et prete pour un deploiement MVP.")

    pdf.ln(3)
    y = pdf.get_y()
    pdf.kpi("Modules API v1", "9", "endpoints groupes", 10, y)
    pdf.kpi("Ecrans dashboard", "6", "tous fonctionnels", 58, y)
    pdf.kpi("Commits git", "16+", "historique propre", 106, y)
    pdf.kpi("Correctifs securite", "15+", "RBAC, JWT, rate-limit", 154, y)
    pdf.ln(24)

    pdf.h2("Indicateurs de maturite")
    pdf.table(
        ["Dimension", "Maturite", "Commentaire"],
        [
            ["Architecture backend", "4/5", "api/services/repositories, pydantic v2, async"],
            ["Securite", "4/5", "JWT types, RBAC, anti-IDOR, rate limiting, CORS"],
            ["Fonctionnalites metier", "4/5", "CRUD complet, IoT, predictions, chatbot IA"],
            ["Frontend / UX", "4/5", "Dashboard temps reel, carte, chat, admin"],
            ["IA / ML", "3/5", "Chatbot IA reel ; ML = regles + pipeline pret"],
            ["Tests automatises", "2/5", "Suite pytest a completer (conftest a migrer)"],
            ["Observabilite", "2/5", "Health check OK ; metrics/Sentry a ajouter"],
            ["DevOps / Prod", "4/5", "Compose prod, CI GitHub Actions, secrets externalises"],
        ],
        widths=[50, 25, 115],
    )

    # ==================== 02 AVANT/APRES ====================
    pdf.section_page(2, "Etat Initial vs Etat Final", "Comparatif par domaine")
    pdf.table(
        ["Domaine", "Etat initial", "Etat final"],
        [
            ["Demarrage", "Crash import (syntaxe + pydantic)", "Demarre - API v1 complete"],
            ["Endpoints metier", "100% stubs 'to be implemented'", "CRUD reels + prediction + chatbot"],
            ["Base de donnees", "Modeles casses, pas de migrations", "6 tables + Alembic + seed data"],
            ["Authentification", "Jamais testee", "Login/register/refresh + RBAC enforced"],
            ["Temps reel", "Aucun", "MQTT -> DB -> seuils -> alertes -> WebSocket"],
            ["Frontend", "Pages marketing, mocks", "Dashboard live, 6 onglets, admin, carte"],
            ["Chatbot", "Service non branche", "IA Groq + persistance DB + grounding"],
            ["Git", "Pas de repository", "16 commits propres sur main"],
            ["Deploiement", "Aucun", "docker-compose.prod + CI GitHub Actions"],
        ],
        widths=[32, 75, 83],
    )

    # ==================== 03 CORRECTIONS/SECURITE ====================
    pdf.section_page(3, "Corrections Critiques et Securite",
                     "Phase 0 - debloatage - Phase 1 securite")
    pdf.h2("3.1 Corrections de demarrage")
    for t in [
        "config.py : erreur de syntaxe 'List[str = [' corrigee",
        "Migration complete pydantic v1 -> v2 (pydantic-settings, ConfigDict, from_attributes, pattern)",
        "alert.py : import Float manquant + attribut 'metadata' (nom reserve SQLAlchemy) renomme",
        "alembic/env.py corrige pour drivers async (asyncpg / aiosqlite)",
        "requirements.txt reecrit : 39 dependances pinées, toutes verifiees",
        "chatbot_service.py reecrit pour LangChain 1.x (ainvoke async, historique borne a 50)",
        "Double/triple requirements obsoletes supprimes, fichiers parasites nettoyes",
    ]:
        pdf.bullet(t)

    pdf.h2("3.2 Durcissement securite")
    pdf.table(
        ["Faille", "Correction appliquee"],
        [
            ["Escalade privileges (role dans UserCreate)", "Champ retire, role 'agent' force serveur, extra=forbid"],
            ["Refresh token accepte comme access token", "Verification type='access' sur JWT + /auth/refresh dedie"],
            ["WebSocket ouvert + rebroadcast brut", "Auth JWT obligatoire (?token=), ping/pong, plus de rebroadcast client"],
            ["Aucun rate limiting", "slowapi : login 5/min, register 10/min"],
            ["Docs /docs exposees en prod", "Desactivees automatiquement si DEBUG=false"],
            ["SECRET_KEY par defaut accepte", "Refus de demarrage si ENVIRONMENT=production"],
            ["CORS trop restrictif (ports dev)", "Origines 3000/3001 + allow_origin_regex en DEBUG"],
            ["IDOR chatbot (historique lisible par tous)", "conversation_id lie au user_id, 403 sinon"],
        ],
        widths=[85, 105],
    )

    pdf.h2("3.3 Restructuration architecture")
    pdf.p("Le backend a ete reorganise en architecture senior : endpoints sous api/v1, "
          "couche repositories (data access), couche services (metier), dependencies "
          "centralisees dans api/deps.py avec fabrique require_roles pour le RBAC.")

    # ==================== 04 API ====================
    pdf.section_page(4, "API Metier Implementee", "9 modules sous /api/v1 - tous reels")
    pdf.table(
        ["Module", "Endpoints cles", "Protections"],
        [
            ["auth", "register, login, me, refresh", "rate-limit, role force"],
            ["users", "list, get, update", "admin only"],
            ["sensors", "list, create, readings", "lecture libre, ecriture admin/researcher"],
            ["alerts", "list, create, update status", "transitions validees (409)"],
            ["predictions", "predict, list, models/metrics", "authentifie"],
            ["chatbot", "chat, history/{id}", "auth + anti-IDOR"],
            ["admin", "dashboard, system/health", "admin only"],
            ["stats", "overview", "tout utilisateur connecte"],
            ["websocket", "sensor-updates", "JWT obligatoire"],
        ],
        widths=[28, 95, 67],
    )
    pdf.ln(3)
    pdf.h2("Regles metier implementees")
    for t in [
        "device_id unique sur les capteurs (409 Conflict)",
        "Transitions d'alertes autorisees uniquement : OPEN -> ACKNOWLEDGED -> RESOLVED/FALSE_POSITIVE",
        "Timestamps acknowledged_at / resolved_at automatiques",
        "Admin ne peut pas se retrograder ou se desactiver lui-meme",
        "Pagination uniforme skip/limit avec bornes (MAX_PAGE_SIZE)",
    ]:
        pdf.bullet(t)

    # ==================== 05 IOT ====================
    pdf.add_page()
    pdf.section_page(5, "Pipeline IoT Temps Reel", "MQTT -> base de donnees -> alertes -> WebSocket")
    pdf.p("Le pipeline complet a ete implemente et verifie de bout en bout :")
    for t in [
        "Client MQTT paho-mqtt 2.x : CallbackAPIVersion.VERSION2, connexion non-bloquante, auto-reconnect",
        "Ingestion : parsing du payload -> upsert capteur (auto-provisioning) -> insertion SensorReading",
        "Mise a jour automatique de last_seen a chaque lecture",
        "Moteur de seuils : temperature, humidite, fumee (config TEMPERATURE_CRITICAL, etc.)",
        "Creation d'alerte dedupliquee : pas de doublon si alerte OPEN sur meme capteur/type",
        "Broadcast WebSocket temps reel : capteurs, alertes, predictions",
        "WebSocket manager partage (core/ws.py) utilise par endpoints ET pipeline ingestion",
        "Verifie : messages MQTT simules -> 4 readings + 1 alerte creee (dedup OK)",
    ]:
        pdf.bullet(t)

    # ==================== 06 ML ====================
    pdf.section_page(6, "Predictions et Machine Learning",
                     "Moteur de regles actif + pipeline ML pret")
    pdf.h2("6.1 Moteur de regles v1 (en production)")
    pdf.p("6 types de desastre evalues par formules ponderees sur les dernieres lectures "
          "capteurs : wildfire, drought, deforestation, flood, storm, pest_outbreak. "
          "Chaque prediction est persistee avec probabilite, severite, confiance, "
          "features utilisees (JSON) et recommandation actionnable.")
    pdf.h2("6.2 Registre ML (pret pour les modeles)")
    for t in [
        "app/ml/prediction_service.py : charge models/<type>.joblib si presents",
        "Priorite au modele ML, fallback automatique sur le moteur de regles",
        "scripts/train_model.py : datasets depuis sensor_readings (fenetres 1h) + labels depuis alerts (horizon 6h)",
        "RandomForest par type de desastre, validation croisee, metriques -> table model_metrics",
        "sklearn en import lazy : l'application fonctionne meme si la DLL native est bloquee",
    ]:
        pdf.bullet(t)
    pdf.h2("6.3 Endpoint predict")
    pdf.p("POST /predictions/predict persiste les resultats et les broadcast en WebSocket. "
          "GET /predictions/ expose la liste paginee filtrable par type et statut.")

    # ==================== 07 CHATBOT ====================
    pdf.section_page(7, "Chatbot IA Conversationnel",
                     "Multi-provider LLM avec grounding sur donnees reelles")
    pdf.h2("7.1 Providers supportes (auto-selection)")
    pdf.table(
        ["Provider", "Modele par defaut", "Cout"],
        [
            ["Groq (configure)", "openai/gpt-oss-120b", "Gratuit (~1000 req/j)"],
            ["OpenAI", "gpt-4-turbo-preview", "Payant"],
            ["xAI (Grok)", "grok-beta", "Payant"],
            ["Gemini", "gemini-1.5-flash", "Gratuit tier"],
            ["Ollama", "llama3.1", "100% local"],
        ],
        widths=[35, 85, 70],
    )
    pdf.h2("7.2 Capacites verifiees")
    for t in [
        "Persistance DB : tables chat_conversations + chat_messages (migration Alembic)",
        "Anti-IDOR : conversation liee au user_id - 403 pour un autre utilisateur (teste)",
        "Grounding : capteurs actifs, mesures recentes, alertes ouvertes, risques predits injectes dans le prompt",
        "Reponses multilingues fr/en/es, historique borne a 50 messages",
        "Fallback hors-ligne par mots-cles si aucune cle API (zero crash)",
        "Reponses IA reelles verifiees : analyse capteurs + risques + recommandations detaillees",
    ]:
        pdf.bullet(t)

    # ==================== 08 FRONTEND ====================
    pdf.add_page()
    pdf.section_page(8, "Ecrans Frontend - Captures Reelles",
                     "12 ecrans captures sur l'application en fonctionnement")
    pdf.shot("01_landing.png", "Page d'accueil publique - vitrine produit")
    pdf.shot("02_login.png", "Connexion - branchee sur la vraie API JWT")
    pdf.shot("03_register.png", "Inscription - role agent force cote serveur")

    pdf.add_page()
    pdf.h1("8.1 Dashboard temps reel", "")
    pdf.shot("04_dashboard_overview.png", "Vue d'ensemble : 4 KPI reels + alertes recentes")
    pdf.shot("05_dashboard_sensors.png", "Capteurs : table reelle (type, batterie, statut)")

    pdf.add_page()
    pdf.h1("8.2 Predictions et Alertes", "")
    pdf.shot("06_dashboard_predictions.png", "Predictions : cartes de risque + bouton 'Lancer une analyse'")
    pdf.shot("07_dashboard_alertes.png", "Alertes : liste reelle avec niveau et statut")

    pdf.add_page()
    pdf.h1("8.3 Carte et Chatbot IA", "")
    pdf.shot("08_dashboard_carte.png", "Carte Leaflet/OpenStreetMap : marqueurs colores par type de capteur")
    pdf.shot("09_dashboard_chatbot.png", "Chatbot IA : conversation reelle fondee sur les donnees live")

    pdf.add_page()
    pdf.h1("8.4 Administration (admin uniquement)", "")
    pdf.shot("10_admin_overview.png", "Vue d'ensemble admin : statistiques systeme detaillees")
    pdf.shot("11_admin_users.png", "Gestion utilisateurs : changement de role, activation/desactivation")
    pdf.shot("12_admin_health.png", "Sante systeme : etat DB / Redis / MQTT")

    pdf.ln(2)
    pdf.h2("Fonctionnalites transverses")
    for t in [
        "WebSocket authentifie : badge Live/Hors ligne, rechargement auto sur alerte/prédiction",
        "Hook useSensorUpdates : connexion WS + reconnexion exponentielle automatique",
        "Refresh token silencieux sur 401 (intercepteur axios) - zero deconnexion intempestive",
        "Middleware Next.js : protection /dashboard et /admin avec redirect ?redirect=",
        "Navigation conditionnelle : lien Administration visible uniquement si role=admin",
        "Skeletons de chargement, etats vides, gestion d'erreurs sur toutes les pages",
    ]:
        pdf.bullet(t)

    # ==================== 09 ARCHITECTURE ====================
    pdf.add_page()
    pdf.section_page(9, "Architecture Logicielle", "Backend restructure + frontend organise")
    pdf.p("Le backend a ete reorganise selon les standards FastAPI senior :")
    pdf.set_font("Courier", "", 7.5)
    pdf.set_text_color(DARK)
    pdf.set_fill_color(245, 248, 245)
    tree = (
        "backend/app/\n"
        "  api/\n"
        "    deps.py                  get_db, get_current_user, require_roles (RBAC)\n"
        "    v1/router.py             aggregation des 9 routers sous /api/v1\n"
        "    v1/endpoints/            auth users sensors predictions alerts chatbot admin stats websocket\n"
        "  core/                      config (pydantic-settings), database, security, limiter, ws\n"
        "  models/                    user, sensor, prediction, alert, chatbot (ORM)\n"
        "  schemas/                   validation Pydantic v2\n"
        "  repositories/              data access layer (sensor, alert, user)\n"
        "  services/                  metier : sensor, alert, user, prediction, ingestion\n"
        "  ml/                        registre modeles sklearn (lazy import)\n"
        "  iot/                       client MQTT paho 2.x non-bloquant\n"
        "  chatbot/                   service LangChain multi-provider\n"
        "  utils/\n"
    )
    pdf.multi_cell(0, 4.2, tree)
    pdf.set_font("Arial", "", 10)
    pdf.ln(3)
    pdf.p("Frontend : app router Next.js 14, modules lib/api.ts (axios + JWT), "
          "stores/auth.ts (zustand persiste), hooks/useSensorUpdates.ts (WebSocket), "
          "composants dashboard/PredictionsTab, ChatbotTab, MapTab, SensorMap, middleware.ts.")

    # ==================== 10 DEVOPS ====================
    pdf.section_page(10, "DevOps et Deploiement Production",
                     "Stack conteneurisee + CI/CD")
    pdf.h2("10.1 docker-compose.prod.yml")
    for t in [
        "postgres (PostGIS 15) : base principale avec extension spatiale",
        "redis : cache + rate limiting + sessions",
        "mosquitto : broker MQTT pour les capteurs IoT",
        "backend : FastAPI non-root, healthcheck, models persistes en volume",
        "frontend : Next.js standalone, build args NEXT_PUBLIC_*",
        "Healthchecks sur tous les services, restart policies, secrets via .env.prod",
    ]:
        pdf.bullet(t)
    pdf.h2("10.2 CI GitHub Actions (.github/workflows/ci.yml)")
    pdf.bullet("Backend : setup-python, install requirements, import check, pytest")
    pdf.bullet("Frontend : setup-node, npm ci, tsc --noEmit, next build")
    pdf.h2("10.3 Correctifs Docker")
    pdf.bullet("Backend : suppression du --reload, utilisateur non-root, HEALTHCHECK HTTP")
    pdf.bullet("Frontend : output='standalone' ajoute a next.config, ARG NEXT_PUBLIC_*")
    pdf.bullet("start.bat : lanceur dev Windows une commande (backend :8000 + frontend :3001)")

    # ==================== 11 TESTS ====================
    pdf.add_page()
    pdf.section_page(11, "Tests et Verifications Effectues",
                     "Validation de bout en bout sur l'application reelle")
    pdf.table(
        ["Test", "Resultat", "Preuve"],
        [
            ["register avec role='admin'", "422 rejete", "Escalade de privileges bloquee"],
            ["register normal", "201 cree, role agent", "Role force cote serveur"],
            ["refresh token comme access", "401 rejete", "Verification type JWT"],
            ["POST /auth/refresh", "200 nouvelle paire", "Rotation fonctionnelle"],
            ["POST capteur en agent", "403", "RBAC require_roles actif"],
            ["Transition alerte invalide", "409", "Machine a etats validee"],
            ["IDOR chatbot user B -> conv A", "403", "Ownership verifie"],
            ["Ingestion MQTT simulee", "4 readings + 1 alerte", "Dedup seuils OK"],
            ["Chatbot Groq reel", "Reponse IA + contexte live", "confidence 0.9, sources live"],
            ["Persistance chatbot", "4 messages en DB", "Historique ordonne"],
            ["tsc --noEmit frontend", "0 erreur", "TypeScript strict propre"],
            ["Import app.main", "OK", "Application demarrable"],
        ],
        widths=[62, 55, 73],
    )

    # ==================== 12 RESTANT ====================
    pdf.section_page(12, "Points Restants et Roadmap",
                     "Transparence technique - ce qui reste a faire")
    pdf.table(
        ["Item", "Statut", "Impact / Action"],
        [
            ["sklearn sur machine locale", "DLL bloquee (Windows App Control)", "S'entraine en CI/Docker/Linux - rules engine en attendant"],
            ["conftest.py tests", "hardcode Postgres", "Migrer vers SQLite memoire pour pytest"],
            ["Redis / MQTT en dev", "non lances localement", "Health 'degraded' - app OK ; lancer en prod"],
            ["Refresh token rotation", "partiel", "Ajouter blacklist Redis + detection reutilisation"],
            ["PostGIS / JSONB", "planifie", "lat/lon en Float actuellement (SQLite-compatible)"],
            ["Observabilite", "planifie", "Ajouter /metrics Prometheus, structlog, Sentry"],
            ["Hydratation auth au reload", "bug detecte", "F5 sur page protegee -> redirect login (fix a faire)"],
            ["Tests frontend", "absents", "Ajouter Jest/Playwright"],
        ],
        widths=[50, 60, 80],
    )
    pdf.ln(4)
    pdf.h2("Roadmap proposee")
    pdf.bullet("CT-1 : corriger l'hydratation du store auth au rechargement (skipHydration)")
    pdf.bullet("CT-2 : migrer conftest.py sur SQLite memoire + completer la suite pytest")
    pdf.bullet("CT-3 : entrainer les modeles ML (train_model.py) en CI ou Docker")
    pdf.bullet("CT-4 : deployer sur Railway/Render/Vercel ou VPS + docker-compose.prod")
    pdf.bullet("CT-5 : observabilite - logs structures, metriques, alerting")

    # ==================== 13 VERDICT ====================
    pdf.section_page(13, "Verdict Final", "Assessment honnete du niveau du projet")
    pdf.p("Forest Ecosystem Monitor est desormais une application full-stack "
          "operationnelle et deployable, et non plus un prototype :")
    pdf.bullet("Backend API v1 complet : 9 modules, RBAC, pagination, validation Pydantic v2", bold_prefix="API : ")
    pdf.bullet("MQTT -> DB -> seuils -> alertes -> WebSocket temps reel authentifie", bold_prefix="IoT : ")
    pdf.bullet("Carte interactive, chatbot IA Groq, predictions, alertes live", bold_prefix="Frontend : ")
    pdf.bullet("Stats systeme, sante services, gestion utilisateurs complete", bold_prefix="Admin : ")
    pdf.bullet("Stack production Docker + CI GitHub Actions + documentation a jour", bold_prefix="DevOps : ")
    pdf.ln(6)
    pdf.set_fill_color(*GREEN_L)
    pdf.set_draw_color(*GREEN)
    y = pdf.get_y()
    pdf.rect(15, y, 180, 22, "DF")
    pdf.set_xy(20, y + 4)
    pdf.set_font("Arial", "B", 12)
    pdf.set_text_color(*GREEN_D)
    pdf.cell(0, 7, "PRÊT POUR UN DEPLOIEMENT MVP", align="C")
    pdf.set_xy(20, y + 12)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(GRAY)
    pdf.cell(0, 6, "Railway / Render / Vercel - ou VPS + docker-compose.prod.yml", align="C")

    pdf.output(OUT)
    print(f"PDF generated: {OUT}")


if __name__ == "__main__":
    build()
