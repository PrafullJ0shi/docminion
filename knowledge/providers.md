# Providers

The published OpenMinion 0.1.22 setup list includes openai, anthropic, openrouter, ollama, cerebras, groq, cortensor-portal and cortensor-router.

- `echo` needs no key. It is useful for configuration and sessions. Official docs say it cannot prove model-selected tool use.
- `cortensor-portal` uses `CORTENSOR_API_KEY` and the OpenAI-compatible endpoint https://api.cortensor.app/v1, recommended model `oss-20b`.
- `cortensor-router` is a direct router, defaulting to http://127.0.0.1:8080/api/v2/completions, also with `CORTENSOR_API_KEY`.
- `ollama` needs no key if a local server is already running.

Portal is optional for this hackathon while access and capacity are limited. Participants without Portal access are not penalized on the core score.
