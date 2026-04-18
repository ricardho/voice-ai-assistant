"""
Testes unitários para o Voice AI Assistant
Execute com: pytest tests/ -v
"""

import os
import pytest
from unittest.mock import patch, MagicMock


# ─────────────────────────────────────────────────────────────
# Testes: Settings
# ─────────────────────────────────────────────────────────────

class TestSettings:
    def test_validate_sem_api_key(self):
        from config.settings import Settings
        s = Settings()
        s.OPENAI_API_KEY = ""
        assert s.validate() is False

    def test_validate_com_api_key(self):
        from config.settings import Settings
        s = Settings()
        s.OPENAI_API_KEY = "sk-test-key-12345"
        assert s.validate() is True

    def test_modelo_whisper_invalido(self):
        from config.settings import Settings
        s = Settings()
        s.OPENAI_API_KEY = "sk-test"
        s.WHISPER_MODEL = "gigante"
        assert s.validate() is False


# ─────────────────────────────────────────────────────────────
# Testes: ChatGPTClient
# ─────────────────────────────────────────────────────────────

class TestChatGPTClient:
    def test_ask_retorna_resposta(self):
        from src.llm.chatgpt_client import ChatGPTClient

        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Olá! Como posso ajudar?"

        with patch("src.llm.chatgpt_client.OpenAI") as MockOpenAI:
            mock_client = MockOpenAI.return_value
            mock_client.chat.completions.create.return_value = mock_response

            client = ChatGPTClient(api_key="sk-test")
            resposta = client.ask("Oi!")

        assert resposta == "Olá! Como posso ajudar?"

    def test_historico_acumulado(self):
        from src.llm.chatgpt_client import ChatGPTClient

        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Resposta 1"

        with patch("src.llm.chatgpt_client.OpenAI") as MockOpenAI:
            mock_client = MockOpenAI.return_value
            mock_client.chat.completions.create.return_value = mock_response

            client = ChatGPTClient(api_key="sk-test")
            client.ask("Pergunta 1")

        assert len(client.history) == 2  # user + assistant

    def test_reset_historico(self):
        from src.llm.chatgpt_client import ChatGPTClient

        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Resposta"

        with patch("src.llm.chatgpt_client.OpenAI") as MockOpenAI:
            mock_client = MockOpenAI.return_value
            mock_client.chat.completions.create.return_value = mock_response

            client = ChatGPTClient(api_key="sk-test")
            client.ask("Teste")
            client.reset_history()

        assert client.history == []


# ─────────────────────────────────────────────────────────────
# Testes: WhisperTranscriber
# ─────────────────────────────────────────────────────────────

class TestWhisperTranscriber:
    def test_modelo_invalido_levanta_excecao(self):
        from src.stt.whisper_transcriber import WhisperTranscriber

        with pytest.raises(ValueError, match="inválido"):
            with patch("src.stt.whisper_transcriber.whisper.load_model"):
                WhisperTranscriber(model_size="enorme")

    def test_transcricao_retorna_texto(self):
        from src.stt.whisper_transcriber import WhisperTranscriber

        with patch("src.stt.whisper_transcriber.whisper.load_model") as mock_load:
            mock_model = MagicMock()
            mock_model.transcribe.return_value = {"text": "  Olá, mundo!  "}
            mock_load.return_value = mock_model

            transcriber = WhisperTranscriber(model_size="base")
            resultado = transcriber.transcribe("audio.wav")

        assert resultado == "Olá, mundo!"


# ─────────────────────────────────────────────────────────────
# Testes: GTTSSynthesizer
# ─────────────────────────────────────────────────────────────

class TestGTTSSynthesizer:
    def test_sintetiza_e_salva(self, tmp_path):
        from src.tts.gtts_synthesizer import GTTSSynthesizer

        output = str(tmp_path / "teste.mp3")

        with patch("src.tts.gtts_synthesizer.gTTS") as MockGTTS:
            mock_tts = MockGTTS.return_value
            synth = GTTSSynthesizer(language="pt")
            synth.synthesize("Olá mundo", output_path=output)

        mock_tts.save.assert_called_once_with(output)

    def test_texto_vazio_levanta_excecao(self):
        from src.tts.gtts_synthesizer import GTTSSynthesizer

        synth = GTTSSynthesizer()
        with pytest.raises(ValueError, match="vazio"):
            synth.synthesize("   ")
