"""
Síntese de voz com Google Text-to-Speech (gTTS)
Converte texto em áudio MP3 e reproduz localmente.
"""

import os
import tempfile
import platform
import subprocess
from gtts import gTTS
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

SUPPORTED_LANGUAGES = {
    "pt": "Português",
    "en": "English",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "ja": "日本語",
    "zh": "中文",
}


class GTTSSynthesizer:
    """
    Converte texto em fala usando Google TTS.

    Salva em MP3 temporário e reproduz com o player padrão do sistema.
    """

    def __init__(self, language: str = "pt", slow: bool = False):
        if language not in SUPPORTED_LANGUAGES:
            logger.warning(
                f"Idioma '{language}' pode não ser suportado. "
                f"Idiomas comuns: {list(SUPPORTED_LANGUAGES.keys())}"
            )

        self.language = language
        self.slow = slow
        logger.info(
            f"gTTS configurado: idioma={language}, "
            f"lento={slow}"
        )

    def synthesize(self, text: str, output_path: str = None) -> str:
        """
        Converte texto em áudio MP3.

        Args:
            text:        Texto a ser convertido.
            output_path: Caminho de saída. Se None, cria arquivo temporário.

        Returns:
            str: Caminho do arquivo MP3 gerado.
        """
        if not text.strip():
            raise ValueError("Texto vazio não pode ser sintetizado.")

        if output_path is None:
            tmp = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
            output_path = tmp.name

        logger.info(f"Sintetizando texto ({len(text)} chars) em '{self.language}'...")

        tts = gTTS(text=text, lang=self.language, slow=self.slow)
        tts.save(output_path)

        logger.info(f"Áudio salvo em: {output_path}")
        return output_path

    def play(self, audio_path: str):
        """
        Reproduz arquivo de áudio MP3.
        Usa o player padrão do sistema operacional.

        Args:
            audio_path: Caminho do arquivo MP3.
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Arquivo não encontrado: {audio_path}")

        system = platform.system()
        logger.info(f"Reproduzindo áudio no {system}: {audio_path}")

        if system == "Darwin":
            subprocess.run(["afplay", audio_path], check=True)
        elif system == "Linux":
            # Tenta mpg123, depois ffplay como fallback
            try:
                subprocess.run(["mpg123", "-q", audio_path], check=True)
            except FileNotFoundError:
                subprocess.run(
                    ["ffplay", "-nodisp", "-autoexit", audio_path],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
        elif system == "Windows":
            import winsound
            winsound.PlaySound(audio_path, winsound.SND_FILENAME)
        else:
            logger.warning(f"Sistema '{system}' não suportado para reprodução automática.")

    def synthesize_and_play(self, text: str) -> str:
        """Atalho: sintetiza e reproduz em sequência."""
        path = self.synthesize(text)
        self.play(path)
        return path

    def cleanup(self, path: str):
        """Remove arquivo de áudio temporário."""
        if os.path.exists(path):
            os.remove(path)
            logger.debug(f"Arquivo removido: {path}")
