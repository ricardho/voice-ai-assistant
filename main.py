"""
Voice AI Assistant - Ponto de entrada principal
Integração: Whisper (STT) + ChatGPT (LLM) + gTTS (TTS)
"""

import sys
from src.pipeline import VoicePipeline
from src.utils.logger import setup_logger
from config.settings import Settings

logger = setup_logger(__name__)


def main():
    print("=" * 50)
    print("  Voice AI Assistant - DIO Challenge")
    print("  Whisper + ChatGPT + gTTS")
    print("=" * 50)

    settings = Settings()

    if not settings.validate():
        logger.error("Configurações inválidas. Verifique o arquivo .env")
        sys.exit(1)

    pipeline = VoicePipeline(settings)

    print("\n[INFO] Sistema iniciado. Pressione Ctrl+C para sair.\n")

    try:
        while True:
            input("\nPressione ENTER para começar a gravar (ou Ctrl+C para sair)...")
            pipeline.run_once()
    except KeyboardInterrupt:
        print("\n\n[INFO] Encerrando o assistente. Até logo!")
        sys.exit(0)


if __name__ == "__main__":
    main()
