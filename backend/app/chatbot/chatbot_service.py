"""
Chatbot Service
AI-powered assistant using LangChain for environmental Q&A.
Persists conversations in DB and grounds answers with live sensor data.
"""

import logging
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import settings
from app.models.alert import Alert, AlertStatus
from app.models.chatbot import ChatConversation, ChatMessage
from app.models.prediction import Prediction
from app.models.sensor import Sensor, SensorReading

logger = logging.getLogger(__name__)

MAX_HISTORY_MESSAGES = 50  # cap conversation history to bound memory usage


class ChatbotService:
    """AI Chatbot service for environmental assistance"""

    def __init__(self):
        self.llm: Optional[ChatOpenAI] = None
        self._initialize_llm()

    def _initialize_llm(self):
        """Initialize the first configured LLM provider"""
        try:
            self.llm = self._build_llm()
            if self.llm:
                logger.info(f"LLM initialized: {self.provider}")
            else:
                logger.warning("No LLM API key configured - using data-driven responses")
        except Exception as e:
            logger.error(f"Error initializing LLM: {e}")
            self.llm = None

    @property
    def provider(self) -> str:
        return getattr(self, "_provider", "none")

    def _build_llm(self):
        """Pick the first available provider. Order: explicit LLM_PROVIDER, then auto."""
        from langchain_openai import ChatOpenAI

        candidates = []
        if settings.LLM_PROVIDER:
            candidates = [settings.LLM_PROVIDER.lower()]
        else:
            candidates = ["openai", "xai", "groq", "gemini", "ollama"]

        for name in candidates:
            try:
                if name == "openai" and settings.OPENAI_API_KEY:
                    self._provider = "openai"
                    return ChatOpenAI(
                        model=settings.OPENAI_MODEL,
                        temperature=settings.LLM_TEMPERATURE,
                        api_key=settings.OPENAI_API_KEY,
                    )
                if name == "xai" and settings.XAI_API_KEY:
                    self._provider = "xai (Grok)"
                    return ChatOpenAI(
                        model=settings.XAI_MODEL,
                        temperature=settings.LLM_TEMPERATURE,
                        api_key=settings.XAI_API_KEY,
                        base_url="https://api.x.ai/v1",
                    )
                if name == "groq" and settings.GROQ_API_KEY:
                    self._provider = "groq"
                    return ChatOpenAI(
                        model=settings.GROQ_MODEL,
                        temperature=settings.LLM_TEMPERATURE,
                        api_key=settings.GROQ_API_KEY,
                        base_url="https://api.groq.com/openai/v1",
                    )
                if name == "gemini" and settings.GEMINI_API_KEY:
                    self._provider = "gemini"
                    from langchain_google_genai import ChatGoogleGenerativeAI
                    return ChatGoogleGenerativeAI(
                        model=settings.GEMINI_MODEL,
                        temperature=settings.LLM_TEMPERATURE,
                        google_api_key=settings.GEMINI_API_KEY,
                    )
                if name == "ollama":
                    self._provider = "ollama (local)"
                    from langchain_ollama import ChatOllama
                    return ChatOllama(
                        model=settings.OLLAMA_MODEL,
                        base_url=settings.OLLAMA_BASE_URL,
                        temperature=settings.LLM_TEMPERATURE,
                    )
            except ImportError as e:
                logger.warning(f"Provider '{name}' unavailable: {e}")
                continue
            except Exception as e:
                logger.error(f"Provider '{name}' init failed: {e}")
                continue
        return None

    def _get_system_prompt(self, language: str = "fr") -> str:
        """Get system prompt based on language"""
        prompts = {
            'fr': """Vous êtes un assistant expert pour la surveillance et la protection des écosystèmes forestiers.
Votre rôle est d'aider les agents forestiers, chercheurs et autorités avec:
- Des informations sur les risques environnementaux (incendies, sécheresses, déforestation)
- Des recommandations basées sur les données des capteurs IoT
- Des explications sur les prédictions du système
- Des conseils de prévention et d'intervention

Les données capteurs et alertes réelles du système vous sont fournies dans le contexte.
Basez vos réponses sur ces données quand elles sont pertinentes.
Soyez professionnel, précis et fournissez des réponses actionables.
Si vous ne connaissez pas la réponse, dites-le honnêtement.""",

            'en': """You are an expert assistant for forest ecosystem monitoring and protection.
Your role is to help forest rangers, researchers, and authorities with:
- Information on environmental risks (wildfires, droughts, deforestation)
- Recommendations based on IoT sensor data
- Explanations of system predictions
- Prevention and intervention advice

Real sensor and alert data from the system is provided in the context.
Base your answers on this data when relevant.
Be professional, precise, and provide actionable responses.
If you don't know the answer, say so honestly.""",

            'es': """Eres un asistente experto en monitoreo y protección de ecosistemas forestales.
Tu rol es ayudar a guardabosques, investigadores y autoridades con:
- Información sobre riesgos ambientales (incendios, sequías, deforestación)
- Recomendaciones basadas en datos de sensores IoT
- Explicaciones de predicciones del sistema
- Consejos de prevención e intervención

Se te proporcionan datos reales de sensores y alertas del sistema en el contexto.
Sé profesional, preciso y proporciona respuestas accionables.
Si no conoces la respuesta, dilo honestamente."""
        }

        return prompts.get(language, prompts['fr'])

    # ---------- Persistence ----------

    async def _get_or_create_conversation(
        self, db: AsyncSession, conversation_id: str, user_id: int, language: str
    ) -> ChatConversation:
        result = await db.execute(
            select(ChatConversation)
            .options(selectinload(ChatConversation.messages))
            .where(ChatConversation.id == conversation_id)
        )
        conv = result.scalar_one_or_none()
        if conv is None:
            conv = ChatConversation(
                id=conversation_id or uuid.uuid4().hex,
                user_id=user_id,
                language=language,
            )
            db.add(conv)
            await db.flush()
        elif conv.user_id != user_id:
            # Anti-IDOR: a conversation belongs to its owner only
            raise PermissionError("Conversation does not belong to this user")
        return conv

    async def _load_history(self, db: AsyncSession, conversation_id: str) -> List[BaseMessage]:
        """Load recent messages as LangChain messages"""
        result = await db.execute(
            select(ChatMessage)
            .where(ChatMessage.conversation_id == conversation_id)
            .order_by(ChatMessage.created_at)
            .limit(MAX_HISTORY_MESSAGES)
        )
        recent = result.scalars().all()
        history: List[BaseMessage] = []
        for m in recent:
            if m.role == "user":
                history.append(HumanMessage(content=m.content))
            elif m.role == "assistant":
                history.append(AIMessage(content=m.content))
        return history

    async def _save_message(self, db: AsyncSession, conversation_id: str, role: str, content: str):
        db.add(ChatMessage(conversation_id=conversation_id, role=role, content=content))
        await db.flush()

    # ---------- Grounding ----------

    async def _build_context(self, db: AsyncSession) -> str:
        """Fetch live system data to ground the assistant's answers"""
        try:
            sensors_total = (await db.execute(select(func.count(Sensor.id)))).scalar() or 0
            sensors_active = (
                await db.execute(select(func.count(Sensor.id)).where(Sensor.is_active == True))
            ).scalar() or 0

            # Latest reading per sensor type (avg across sensors)
            latest_sub = (
                select(
                    Sensor.sensor_type,
                    SensorReading.value,
                    func.row_number()
                    .over(partition_by=Sensor.id, order_by=SensorReading.timestamp.desc())
                    .label("rn"),
                )
                .join(SensorReading, SensorReading.sensor_id == Sensor.id)
                .subquery()
            )
            rows = (
                await db.execute(
                    select(latest_sub.c.sensor_type, latest_sub.c.value).where(latest_sub.c.rn == 1)
                )
            ).all()
            by_type: Dict[str, List[float]] = {}
            for stype, value in rows:
                by_type.setdefault(stype, []).append(value)
            readings = {k: round(sum(v) / len(v), 1) for k, v in by_type.items()}

            open_alerts = (
                await db.execute(
                    select(func.count(Alert.id)).where(Alert.status == AlertStatus.OPEN.value)
                )
            ).scalar() or 0
            critical_alerts = (
                await db.execute(
                    select(Alert.title)
                    .where(Alert.status == AlertStatus.OPEN.value)
                    .order_by(Alert.triggered_at.desc())
                    .limit(3)
                )
            ).scalars().all()

            top_predictions = (
                await db.execute(
                    select(Prediction.disaster_type, Prediction.probability, Prediction.severity)
                    .order_by(Prediction.created_at.desc())
                    .limit(60)
                )
            ).all()
            # Keep only the most recent prediction per disaster type
            seen = set()
            risks = []
            for dtype, prob, sev in top_predictions:
                if dtype not in seen:
                    seen.add(dtype)
                    risks.append(f"{dtype}:{prob:.0%}({sev})")
                if len(risks) >= 4:
                    break

            return (
                f"Capteurs: {sensors_active}/{sensors_total} actifs. "
                f"Dernières mesures: {readings}. "
                f"Alertes ouvertes: {open_alerts}. "
                f"Alertes critiques récentes: {critical_alerts or 'aucune'}. "
                f"Risques prédits récents: {risks or 'aucun'}."
            )
        except Exception as e:
            logger.warning(f"Context build failed: {e}")
            return ""

    # ---------- Public API ----------

    async def chat(
        self,
        db: AsyncSession,
        message: str,
        conversation_id: Optional[str],
        language: str,
        user_id: int,
    ) -> Dict:
        """Process a chat message, persist it, and return a grounded response"""
        conv_id = conversation_id or uuid.uuid4().hex
        try:
            conv = await self._get_or_create_conversation(db, conv_id, user_id, language)
            conv_id = conv.id

            await self._save_message(db, conv_id, "user", message)

            context = await self._build_context(db)
            history = await self._load_history(db, conv_id)

            if not self.llm:
                answer = self._data_response(message, language)
                await self._save_message(db, conv_id, "assistant", answer)
                return {
                    "message": answer,
                    "conversation_id": conv_id,
                    "sources": ["live_sensor_data"],
                    "confidence": 0.8,
                }

            # Inject grounding context into the system prompt
            system_content = self._get_system_prompt(language)
            if context:
                system_content += f"\n\nDonnées actuelles du système: {context}"
            messages: List[BaseMessage] = [SystemMessage(content=system_content)] + history

            response = await self.llm.ainvoke(messages)
            answer = response.content if isinstance(response.content, str) else str(response.content)

            await self._save_message(db, conv_id, "assistant", answer)
            return {
                "message": answer,
                "conversation_id": conv_id,
                "sources": ["live_sensor_data"],
                "confidence": 0.9,
            }

        except PermissionError:
            raise
        except Exception as e:
            logger.error(f"Chat error: {e}")
            # Still return a graceful fallback
            fallback = self._data_response(message, language)
            return {
                "message": fallback,
                "conversation_id": conv_id,
                "sources": [],
                "confidence": 0.5,
            }

    def _data_response(self, message: str, language: str) -> str:
        """Offline fallback: keyword-based answers (used when OpenAI is unavailable)"""
        msg = message.lower()
        lang = language if language in ("fr", "en", "es") else "fr"

        templates = {
            "fr": {
                "fire": "D'après les dernières données des capteurs, le risque d'incendie est actuellement évalué à partir de la température, de l'humidité et des capteurs de fumée. Consultez l'onglet Prédictions pour le détail par zone.",
                "sensor": "Le réseau compte plusieurs capteurs IoT déployés sur les zones forestières. L'onglet Capteurs du tableau de bord liste leur état, batterie et dernière mesure.",
                "alert": "Les alertes ouvertes sont visibles dans l'onglet Alertes et sur la carte. Les agents peuvent les acquitter ou les résoudre depuis l'interface.",
                "default": "Je suis l'assistant Forest Monitor. Posez-moi une question sur les capteurs, les risques d'incendie, de sécheresse ou les alertes actives.",
            },
            "en": {
                "fire": "Based on the latest sensor readings, wildfire risk is assessed from temperature, humidity and smoke sensors. See the Predictions tab for per-zone details.",
                "sensor": "The network includes several IoT sensors deployed across forest zones. The Sensors tab lists their status, battery and latest readings.",
                "alert": "Open alerts are visible in the Alerts tab and on the map. Agents can acknowledge or resolve them from the interface.",
                "default": "I'm the Forest Monitor assistant. Ask me about sensors, wildfire or drought risks, or active alerts.",
            },
            "es": {
                "fire": "Según las últimas lecturas de los sensores, el riesgo de incendio se evalúa a partir de temperatura, humedad y sensores de humo. Consulte la pestaña Predicciones.",
                "sensor": "La red incluye varios sensores IoT desplegados en zonas forestales. La pestaña Sensores muestra su estado, batería y últimas lecturas.",
                "alert": "Las alertas abiertas se ven en la pestaña Alertas y en el mapa. Los agentes pueden confirmarlas o resolverlas desde la interfaz.",
                "default": "Soy el asistente Forest Monitor. Pregúnteme sobre sensores, riesgos de incendio o sequía, o alertas activas.",
            },
        }
        t = templates[lang]
        if any(k in msg for k in ("incend", "feu", "fire", "flam")):
            return t["fire"]
        if any(k in msg for k in ("capteur", "sensor", "iot")):
            return t["sensor"]
        if any(k in msg for k in ("alerte", "alert", "urgence", "danger")):
            return t["alert"]
        return t["default"]

    async def get_history(self, db: AsyncSession, conversation_id: str, user_id: int) -> List[Dict]:
        """Return conversation history as plain dicts (DB-backed, owner-checked)"""
        result = await db.execute(
            select(ChatConversation)
            .options(selectinload(ChatConversation.messages))
            .where(ChatConversation.id == conversation_id)
        )
        conv = result.scalar_one_or_none()
        if conv is None:
            return []
        if conv.user_id != user_id:
            raise PermissionError("Conversation does not belong to this user")
        return [
            {"role": m.role, "content": m.content, "created_at": m.created_at.isoformat() if m.created_at else ""}
            for m in sorted(conv.messages, key=lambda x: x.created_at or datetime.min.replace(tzinfo=timezone.utc))
        ]

    async def clear_conversation(self, db: AsyncSession, conversation_id: str, user_id: int):
        """Delete a conversation (owner only)"""
        conv = await self._get_or_create_conversation(db, conversation_id, user_id, "fr")
        await db.delete(conv)
        await db.flush()


# Global chatbot service instance
chatbot_service = ChatbotService()
