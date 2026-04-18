"""
Pipeline principal: orquestra STT → LLM → TTS
"""

import time
from src.stt.whisper_transcriber import WhisperTranscriber
from src.stt.audio_recorder import AudioRecorder
from src.llm.chatgpt_client import ChatGPTClient
from src.tts.gtts_synthesizer import GTTSSynthesizer
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class VoicePipeline:
    """
    Orquestra o fluxo completo:
    Microfone → Whisper → ChatGPT → gTTS → Áudio
    """

    def __init__(self, settings):
        self.settings = settings
        logger.info("Inicializando componentes do pipeline...")

        self.recorder = AudioRecorder(
            duration=settings.RECORDING_DURATION,
            sample_rate=settings.SAMPLE_RATE,
        )
        self.transcriber = WhisperTranscriber(
            model_size=settings.WHISPER_MODEL,
            language=settings.INPUT_LANGUAGE,
        )
        self.llm = ChatGPTClient(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            system_prompt=settings.SYSTEM_PROMPT,
        )
        self.synthesizer = GTTSSynthesizer(
            language=settings.OUTPUT_LANGUAGE,
            slow=settings.TTS_SLOW,
        )

        logger.info("Pipeline pronto.")

    def run_once(self):
        """Executa um ciclo completo de pergunta e resposta."""
        try:
            # ETAPA 1: Gravar áudio
            print("\n[🎙️  Gravando...] Fale agora!")
            audio_path = self.recorder.record()
            print("[✓] Gravação concluída.")

            # ETAPA 2: Transcrever com Whisper
            print("[🔄] Transcrevendo com Whisper...")
            start = time.time()
            transcript = self.transcriber.transcribe(audio_path)
            elapsed = time.time() - start
            print(f"[✓] Transcrição ({elapsed:.1f}s): \"{transcript}\"")

            if not transcript.strip():
                print("[!] Nenhuma fala detectada. Tente novamente.")
                return

            # ETAPA 3: Gerar resposta com ChatGPT
            print("[🤖] Gerando resposta com ChatGPT...")
            start = time.time()
            response = self.llm.ask(transcript)
            elapsed = time.time() - start
            print(f"[✓] Resposta ({elapsed:.1f}s): \"{response}\"")

            # ETAPA 4: Sintetizar voz com gTTS
            print("[🔊] Sintetizando voz com gTTS...")
            audio_response_path = self.synthesizer.synthesize(response)
            print("[✓] Áudio gerado.")

            # ETAPA 5: Reproduzir resposta
            print("[▶️ ] Reproduzindo resposta...")
            self.synthesizer.play(audio_response_path)
            print("[✓] Reprodução concluída.")

        except Exception as e:
            logger.error(f"Erro no pipeline: {e}")
            print(f"\n[ERRO] {e}")
