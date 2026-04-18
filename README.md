# 🎙️ Voice AI Assistant

> Assistente de voz multi-idioma com **Whisper + ChatGPT + gTTS** — Desafio DIO

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-Whisper%20%2B%20ChatGPT-412991?logo=openai)](https://openai.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📌 Sobre o Projeto

Sistema de conversação por voz que integra três tecnologias de IA:

| Componente | Tecnologia | Função |
|---|---|---|
| Speech-to-Text | OpenAI Whisper | Transcreve e traduz voz para texto |
| Processamento | OpenAI ChatGPT | Compreende e gera respostas |
| Text-to-Speech | Google gTTS | Converte resposta em fala |

O usuário fala → o sistema entende, pensa e responde em voz alta.
Suporta múltiplos idiomas (PT, EN, ES, FR, DE e mais).

---

## 🏗️ Arquitetura

```
voice-ai-assistant/
│
├── main.py                    # Ponto de entrada
│
├── config/
│   └── settings.py            # Configurações via .env
│
├── src/
│   ├── pipeline.py            # Orquestrador STT → LLM → TTS
│   │
│   ├── stt/                   # Speech-to-Text
│   │   ├── audio_recorder.py  # Gravação via microfone
│   │   └── whisper_transcriber.py  # Transcrição com Whisper
│   │
│   ├── llm/                   # Large Language Model
│   │   └── chatgpt_client.py  # Cliente ChatGPT com histórico
│   │
│   ├── tts/                   # Text-to-Speech
│   │   └── gtts_synthesizer.py  # Síntese de voz com gTTS
│   │
│   └── utils/
│       └── logger.py          # Logger centralizado
│
├── tests/
│   └── test_pipeline.py       # Testes unitários (pytest)
│
├── .env.example               # Template de configuração
├── requirements.txt           # Dependências Python
└── README.md
```

### Fluxo de execução

```
[Microfone] → [AudioRecorder] → [WAV]
                                  ↓
                         [WhisperTranscriber]
                          (Whisper OpenAI)
                                  ↓
                           [Texto transcrito]
                                  ↓
                          [ChatGPTClient]
                          (GPT-3.5/GPT-4)
                                  ↓
                           [Texto da resposta]
                                  ↓
                         [GTTSSynthesizer]
                          (Google gTTS)
                                  ↓
                          [MP3] → [Reprodução]
```

---

## ⚙️ Pré-requisitos

- Python 3.9 ou superior
- Chave de API da OpenAI → [obter aqui](https://platform.openai.com/api-keys)
- ffmpeg instalado no sistema

### Instalar ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows — baixe em https://ffmpeg.org/download.html
```

### Instalar player de áudio (Linux)

```bash
sudo apt install mpg123
# ou
sudo apt install ffmpeg  # ffplay como fallback
```

---

## 🚀 Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/voice-ai-assistant.git
cd voice-ai-assistant

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env e adicione sua OPENAI_API_KEY
```

---

## 🔧 Configuração

Edite o arquivo `.env` com suas preferências:

```env
# Obrigatório
OPENAI_API_KEY=sk-sua-chave-aqui

# Modelo do ChatGPT (gpt-3.5-turbo é o padrão)
OPENAI_MODEL=gpt-3.5-turbo

# Modelo do Whisper: tiny | base | small | medium | large
WHISPER_MODEL=base

# Idioma de entrada e saída (código ISO 639-1)
INPUT_LANGUAGE=pt
OUTPUT_LANGUAGE=pt

# Duração da gravação em segundos
RECORDING_DURATION=5
```

---

## ▶️ Como usar

```bash
python main.py
```

Siga as instruções no terminal:

1. Pressione **ENTER** para começar a gravar
2. **Fale** sua pergunta ou comando
3. Aguarde a **resposta em voz alta**
4. Pressione **ENTER** novamente para a próxima pergunta
5. **Ctrl+C** para encerrar

---

## 🧪 Testes

```bash
# Instale o pytest
pip install pytest

# Execute os testes
pytest tests/ -v
```

---

## 🌐 Idiomas suportados

| Código | Idioma |
|--------|--------|
| `pt` | Português |
| `en` | English |
| `es` | Español |
| `fr` | Français |
| `de` | Deutsch |
| `it` | Italiano |
| `ja` | 日本語 |
| `zh` | 中文 |

---

## 📦 Tecnologias

- [openai-whisper](https://github.com/openai/whisper) — STT local, sem custo de API
- [openai](https://github.com/openai/openai-python) — SDK oficial da OpenAI
- [gTTS](https://github.com/pndurette/gTTS) — Google Text-to-Speech
- [sounddevice](https://github.com/spatialaudio/python-sounddevice) — Gravação de microfone
- [python-dotenv](https://github.com/theskumar/python-dotenv) — Gerenciamento de variáveis de ambiente

---

## 🤝 Contribuindo

1. Faça um **fork** do projeto
2. Crie sua branch: `git checkout -b feature/nova-funcionalidade`
3. Commit suas mudanças: `git commit -m 'feat: adiciona nova funcionalidade'`
4. Push para a branch: `git push origin feature/nova-funcionalidade`
5. Abra um **Pull Request**

---

## 📄 Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE) para mais informações.

---

Desenvolvido como parte do **Desafio DIO** — Speech AI com Python 🚀
