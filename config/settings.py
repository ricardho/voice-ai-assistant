"""
Configurações centralizadas via variáveis de ambiente (.env)
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Lê e valida todas as configurações do projeto."""

    # OpenAI
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

    # Whisper
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "base")
    INPUT_LANGUAGE: str = os.getenv("INPUT_LANGUAGE", "pt")

    # Gravação
    RECORDING_DURATION: int = int(os.getenv("RECORDING_DURATION", "5"))
    SAMPLE_RATE: int = int(os.getenv("SAMPLE_RATE", "16000"))

    # gTTS
    OUTPUT_LANGUAGE: str = os.getenv("OUTPUT_LANGUAGE", "pt")
    TTS_SLOW: bool = os.getenv("TTS_SLOW", "false").lower() == "true"

    # Assistente
    SYSTEM_PROMPT: str = os.getenv(
        "SYSTEM_PROMPT",
        (
            "Você é um assistente de voz inteligente e prestativo. "
            "Responda de forma clara e concisa, pois suas respostas serão lidas em voz alta. "
            "Evite markdown e listas com símbolos. Seja direto e objetivo."
        ),
    )

    def validate(self) -> bool:
        """Verifica se as configurações obrigatórias estão presentes."""
        errors = []

        if not self.OPENAI_API_KEY:
            errors.append("OPENAI_API_KEY não definida no .env")

        if self.WHISPER_MODEL not in ["tiny", "base", "small", "medium", "large"]:
            errors.append(f"WHISPER_MODEL inválido: '{self.WHISPER_MODEL}'")

        if self.RECORDING_DURATION < 1 or self.RECORDING_DURATION > 60:
            errors.append("RECORDING_DURATION deve estar entre 1 e 60 segundos")

        for error in errors:
            print(f"[ERRO DE CONFIGURAÇÃO] {error}")

        return len(errors) == 0

    def __repr__(self):
        return (
            f"Settings("
            f"model={self.OPENAI_MODEL}, "
            f"whisper={self.WHISPER_MODEL}, "
            f"input_lang={self.INPUT_LANGUAGE}, "
            f"output_lang={self.OUTPUT_LANGUAGE}, "
            f"duration={self.RECORDING_DURATION}s)"
        )
