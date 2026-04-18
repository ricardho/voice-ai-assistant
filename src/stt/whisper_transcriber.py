"""
Transcrição de áudio usando Whisper (OpenAI)
Suporta múltiplos idiomas com tradução automática para inglês.
"""

import whisper
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

SUPPORTED_MODELS = ["tiny", "base", "small", "medium", "large"]


class WhisperTranscriber:
    """
    Transcreve áudio para texto usando OpenAI Whisper local.

    Models disponíveis (trade-off velocidade × precisão):
        tiny   ~39M params  — mais rápido, menor precisão
        base   ~74M params
        small  ~244M params
        medium ~769M params
        large  ~1550M params — mais lento, maior precisão
    """

    def __init__(self, model_size: str = "base", language: str = None):
        if model_size not in SUPPORTED_MODELS:
            raise ValueError(
                f"Modelo '{model_size}' inválido. Use: {SUPPORTED_MODELS}"
            )

        logger.info(f"Carregando modelo Whisper '{model_size}'...")
        self.model = whisper.load_model(model_size)
        self.language = language
        logger.info("Whisper carregado.")

    def transcribe(self, audio_path: str, translate: bool = False) -> str:
        """
        Transcreve um arquivo de áudio.

        Args:
            audio_path: Caminho do arquivo WAV/MP3.
            translate:  Se True, traduz para inglês automaticamente.

        Returns:
            str: Texto transcrito.
        """
        logger.info(f"Transcrevendo: {audio_path}")

        options = {
            "task": "translate" if translate else "transcribe",
        }
        if self.language:
            options["language"] = self.language

        result = self.model.transcribe(audio_path, **options)
        text = result["text"].strip()

        logger.info(f"Transcrição: {text}")
        return text

    def detect_language(self, audio_path: str) -> str:
        """Detecta o idioma do áudio sem transcrever."""
        audio = whisper.load_audio(audio_path)
        audio = whisper.pad_or_trim(audio)
        mel = whisper.log_mel_spectrogram(audio).to(self.model.device)
        _, probs = self.model.detect_language(mel)
        detected = max(probs, key=probs.get)
        logger.info(f"Idioma detectado: {detected}")
        return detected
