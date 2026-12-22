"""
Chatbot Service
AI-powered assistant using LangChain for environmental Q&A
"""

import logging
from typing import Dict, List, Optional

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.core.config import settings

logger = logging.getLogger(__name__)

MAX_HISTORY_MESSAGES = 50  # cap conversation history to bound memory usage


class ChatbotService:
    """AI Chatbot service for environmental assistance"""

    def __init__(self):
        self.llm: Optional[ChatOpenAI] = None
        self.conversations: Dict[str, List[BaseMessage]] = {}
        self._initialize_llm()

    def _initialize_llm(self):
        """Initialize OpenAI LLM"""
        try:
            if settings.OPENAI_API_KEY:
                self.llm = ChatOpenAI(
                    model=settings.OPENAI_MODEL,
                    temperature=settings.OPENAI_TEMPERATURE,
                    api_key=settings.OPENAI_API_KEY,
                )
                logger.info("OpenAI LLM initialized")
            else:
                logger.warning("OpenAI API key not configured - using mock responses")

        except Exception as e:
            logger.error(f"Error initializing LLM: {e}")

    def _get_system_prompt(self, language: str = "fr") -> str:
        """Get system prompt based on language"""
        prompts = {
            'fr': """Vous êtes un assistant expert pour la surveillance et la protection des écosystèmes forestiers.
Votre rôle est d'aider les agents forestiers, chercheurs et autorités avec:
- Des informations sur les risques environnementaux (incendies, sécheresses, déforestation)
- Des recommandations basées sur les données des capteurs IoT
- Des explications sur les prédictions du système
- Des conseils de prévention et d'intervention

Soyez professionnel, précis et fournissez des réponses actionables.
Si vous ne connaissez pas la réponse, dites-le honnêtement.""",

            'en': """You are an expert assistant for forest ecosystem monitoring and protection.
Your role is to help forest rangers, researchers, and authorities with:
- Information on environmental risks (wildfires, droughts, deforestation)
- Recommendations based on IoT sensor data
- Explanations of system predictions
- Prevention and intervention advice

Be professional, precise, and provide actionable responses.
If you don't know the answer, say so honestly.""",

            'es': """Eres un asistente experto en monitoreo y protección de ecosistemas forestales.
Tu rol es ayudar a guardabosques, investigadores y autoridades con:
- Información sobre riesgos ambientales (incendios, sequías, deforestación)
- Recomendaciones basadas en datos de sensores IoT
- Explicaciones de predicciones del sistema
- Consejos de prevención e intervención

Sé profesional, preciso y proporciona respuestas accionables.
Si no conoces la respuesta, dilo honestamente."""
        }

        return prompts.get(language, prompts['fr'])

    async def chat(
        self,
        message: str,
        conversation_id: str,
        language: str = "fr"
    ) -> Dict:
        """
        Process chat message and return response

        Args:
            message: User message
            conversation_id: Unique conversation identifier
            language: Language code (fr, en, es)

        Returns:
            Dictionary with response and metadata
        """
        try:
            history = self.conversations.setdefault(conversation_id, [])

            # Ensure system prompt is first message of the conversation
            if not history or not isinstance(history[0], SystemMessage):
                history.insert(0, SystemMessage(content=self._get_system_prompt(language)))

            history.append(HumanMessage(content=message))

            if not self.llm:
                # Mock response if OpenAI not configured
                result = self._mock_response(message, conversation_id, language)
                history.append(AIMessage(content=result["message"]))
                if len(history) > MAX_HISTORY_MESSAGES + 1:
                    history[:] = [history[0]] + history[-MAX_HISTORY_MESSAGES:]
                return result

            response = await self.llm.ainvoke(history)

            history.append(AIMessage(content=response.content))

            # Bound memory: keep system prompt + last N messages
            if len(history) > MAX_HISTORY_MESSAGES + 1:
                history[:] = [history[0]] + history[-MAX_HISTORY_MESSAGES:]

            return {
                "message": response.content,
                "conversation_id": conversation_id,
                "sources": [],
                "confidence": 0.9
            }

        except Exception as e:
            logger.error(f"Chat error: {e}")
            return self._mock_response(message, conversation_id, language)

    def _mock_response(self, message: str, conversation_id: str, language: str) -> Dict:
        """Mock response for demo/testing"""
        responses = {
            'fr': [
                "Je suis là pour vous aider avec la surveillance forestière. Que souhaitez-vous savoir ?",
                "Les capteurs IoT indiquent des conditions normales actuellement. Souhaitez-vous voir les données détaillées ?",
                "Le système de prédiction est opérationnel. Les risques actuels sont faibles.",
                "Pour plus d'informations sur les incendies de forêt, je recommande de consulter le module de prédictions."
            ],
            'en': [
                "I'm here to help with forest monitoring. What would you like to know?",
                "IoT sensors indicate normal conditions currently. Would you like to see detailed data?",
                "The prediction system is operational. Current risks are low.",
                "For more information on wildfires, I recommend checking the predictions module."
            ],
            'es': [
                "Estoy aquí para ayudar con el monitoreo forestal. ¿Qué le gustaría saber?",
                "Los sensores IoT indican condiciones normales actualmente. ¿Le gustaría ver datos detallados?",
                "El sistema de predicción está operativo. Los riesgos actuales son bajos.",
                "Para más información sobre incendios forestales, recomiendo consultar el módulo de predicciones."
            ]
        }

        mock_responses = responses.get(language, responses['fr'])
        response = mock_responses[0]  # Default to first response

        return {
            "message": response,
            "conversation_id": conversation_id,
            "sources": [],
            "confidence": 0.7
        }

    def clear_conversation(self, conversation_id: str):
        """Clear conversation history"""
        self.conversations.pop(conversation_id, None)

    def get_history(self, conversation_id: str) -> List[Dict]:
        """Return conversation history as plain dicts (for API/persistence)"""
        history = self.conversations.get(conversation_id, [])
        return [
            {
                "role": "system" if isinstance(m, SystemMessage)
                        else "assistant" if isinstance(m, AIMessage)
                        else "user",
                "content": m.content if isinstance(m.content, str) else str(m.content),
            }
            for m in history
        ]


# Global chatbot service instance
chatbot_service = ChatbotService()
