# Contributing to Humanly

Thanks for helping improve Humanly.

## Local Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and adjust settings if needed (never commit `.env`):
   ```bash
   cp .env.example .env
   ```

## Running Tests

Run the full unit test suite before opening a pull request:

```bash
python3 -m unittest discover tests -v
```

## Pull Request Guidelines

- Keep changes focused and small.
- Add or update unit tests for any behavior change.
- Never commit API keys, `.env`, or local `rewriter.db` files.
