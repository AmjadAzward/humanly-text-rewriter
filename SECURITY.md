# Security Policy

## Privacy & Local-First Design

Humanly is designed to run locally with Ollama by default so your text stays on your machine.

If you configure a remote OpenAI-compatible provider (such as Gemini, OpenRouter, or OpenAI) in `.env` or deployment environment variables:
- Never commit `.env` or real API keys to source control.
- Keep `.env.example` free of real credentials.
- Change `SECRET_KEY` to a strong random value before exposing the server publicly.
- Remember that optional author notes and source text are sent to whichever provider you configure in `AI_BASE_URL`.

## Reporting Issues

If you notice a security issue or accidental secret exposure, please open a private report or issue without posting sensitive keys or private user text.
