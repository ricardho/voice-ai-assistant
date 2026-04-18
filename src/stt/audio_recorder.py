"""
Captura de áudio do microfone usando sounddevice + scipy
"""

import os
import tempfile
import numpy as np
import sounddevice as sd
import scipy.io.wavfile as wav
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class AudioRecorder:
    """Grava áudio do microfone e salva como arquivo WAV."""

    def __init__(self, duration: int = 5, sample_rate: int = 16000):
        self.duration = duration
        self.sample_rate = sample_rate

    def record(self, output_path: str = None) -> str:
        """
        Grava áudio por `duration` segundos.

        Returns:
            str: Caminho do arquivo WAV gerado.
        """
        logger.info(f"Gravando por {self.duration}s a {self.sample_rate}Hz...")

        audio_data = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
        )
        sd.wait()

        audio_data = np.squeeze(audio_data)
        audio_int16 = (audio_data * 32767).astype(np.int16)

        if output_path is None:
            tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
            output_path = tmp.name

        wav.write(output_path, self.sample_rate, audio_int16)
        logger.info(f"Áudio salvo em: {output_path}")
        return output_path

    def cleanup(self, path: str):
        """Remove arquivo temporário de áudio."""
        if os.path.exists(path):
            os.remove(path)
            logger.debug(f"Arquivo removido: {path}")
