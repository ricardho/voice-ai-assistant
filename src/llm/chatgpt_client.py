"""
Cliente para a API do ChatGPT (OpenAI)
Mantém histórico de conversa para contexto multi-turno.
"""

from openai import OpenAI
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

DEFAULT_SYSTEM_PROMPT = (
    "Você é um assistente de voz inteligente e prestativo. "
    "Responda de forma clara e concisa, pois suas respostas serão lidas em voz alta. "
    "Evite formatações como listas com asteriscos ou markdown. "
    "Prefira respostas curtas e diretas."
)


class ChatGPTClient:
    """
    Envia perguntas ao ChatGPT e mantém histórico de conversa.

    O histórico permite conversas multi-turno com contexto acumulado.
    Use `reset_history()` para iniciar uma nova conversa.
    """

    def __init__(
        self,
        api_key: str,
        model: str = "gpt-3.5-turbo",
        system_prompt: str = DEFAULT_SYSTEM_PROMPT,
        max_tokens: int = 500,
    ):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.max_tokens = max_tokens
        self.history = []
        self.system_prompt = system_prompt

        logger.info(f"ChatGPT configurado com modelo: {model}")

    def ask(self, user_message: str) -> str:
        """
        Envia mensagem e retorna a resposta do modelo.

        Args:
            user_message: Pergunta ou comando do usuário.

        Returns:
            str: Resposta gerada pelo ChatGPT.
        """
        self.history.append({"role": "user", "content": user_message})

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history,
        ]

        logger.info(f"Enviando para ChatGPT ({self.model}): {user_message[:80]}...")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=self.max_tokens,
            temperature=0.7,
        )

        answer = response.choices[0].message.content.strip()
        self.history.append({"role": "assistant", "content": answer})

        logger.info(f"Resposta recebida: {answer[:80]}...")
        return answer

    def reset_history(self):
        """Limpa o histórico da conversa."""
        self.history = []
        logger.info("Histórico de conversa resetado.")

    def get_history(self) -> list:
        """Retorna o histórico completo da conversa."""
        return self.history.copy()
