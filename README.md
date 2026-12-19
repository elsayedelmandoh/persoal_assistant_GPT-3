# Personal Assistant

## Demo

Also on YouTube: [personal-assistant-speech-text - personal assistant demo](https://youtu.be/eHFv6HdPW7Q).

## Table of Contents

- [Overview](#overview)
- [How it works](#how-it-works)
- [Run it](#run-it)
- [The notebook](#the-notebook)
- [What each file holds](#what-each-file-holds)
- [License](#license)
- [Author](#author)

## Overview

A Streamlit assistant that answers with Gemini, `gemini-flash-latest` through Gemini's
OpenAI-compatible endpoint. It can take the question from a microphone through Google's
speech recognition or from a text box, and it reads the reply back with pyttsx3. The speech
path needs a local microphone, so in a browser the assistant runs on text.

Hugging Face: [personal-assistant-speech-text](https://huggingface.co/spaces/elsayedelmandoh/personal-assistant-speech-text) - the Space behind the demo.

## How it works

- **Model.** `gemini-flash-latest`, called through Gemini's OpenAI-compatible chat endpoint, so the code keeps the OpenAI SDK and the same chat-completions call. The key is read from the `GEMINI_API_KEY` environment variable, never from the file. The client is built on the first question, not at import, so the module imports without a key and the app stops with a clear message telling you to set one when it is missing.
- **Answers.** One user message per request, `max_tokens` 100, temperature 0.7. Answers are short by design.
- **Speech in.** `speech_recognition` records from the default microphone and transcribes with Google's Web Speech API. This needs a microphone and PyAudio, so it works locally, not on a server.
- **Speech out.** `pyttsx3` speaks the answer at rate 150.

## Run it

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key
streamlit run main.py
```

`GEMINI_API_KEY` is only needed to answer a question: `python -c "import main"` succeeds without it, and asking without it stops with a message naming the variable to set.

A screen recording of the app answering a typed question: [docs/videos/personal-assistant-demo.mp4](docs/videos/personal-assistant-demo.mp4)

## The notebook

`notebook.ipynb` is the earlier prototype: OpenAI GPT-3 (`text-davinci-003`) behind a Flask
app with an `index.html` template. It is kept for history. It does not run as it stands,
because it expects a `templates/index.html` that is not in the repo and an OpenAI key.

## What each file holds

- `main.py` the Streamlit app on Gemini
- `notebook.ipynb` the old GPT-3 and Flask prototype
- `note.txt` learning notes and links collected while building it
- `presentation.pdf` the original course presentation
- `docs/videos/personal-assistant-demo.mp4` the demo recording
- `requirements.txt`, `LICENSE`

## License

MIT. See [LICENSE](LICENSE).

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
