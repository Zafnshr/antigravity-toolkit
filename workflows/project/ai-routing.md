---
description: AI provider routing strategy for El 3awatleya
---

## User-Facing AI (content generation for students)

### Provider Priority
1. Groq (free-tier primary)
2. OpenRouter free models (fallback chain)
3. Gemini (legacy/BYOK path)

### Task Routing
- Flash quiz generation: structured JSON first, fastest Groq text model.
- Didactic synthesis: reasoning-heavy model first, fallback to lower-latency options.
- Vision extraction: Groq vision endpoint only.
- Tutor/explanations: low-latency text model with concise medical rationale style.

### OpenRouter Free Model Fallback Chain
When Groq is unavailable or rate-limited:
1. **Qwen 3.6 Plus (qwen/qwen3.6-plus:free)** — strongest for structured JSON output. Use for anything requiring massive context because of its 1M token window and fast generation. It has built-in always-on chain-of-thought reasoning, making it more reliable for structured medical JSON outputs.
2. **GLM 4.5 Air** (free) — decent reasoning fallback
3. **Llama 3.3 70B Instruct** (free) — solid text generation

## Guardrails
- Do not use paid models in default project flows.
- Keep retry/fallback order explicit per endpoint.
- Enforce endpoint rate limits before model invocation.
- Normalize malformed model output before persisting.
- All AI outputs must pass Zod schema validation before storage.
- Medical content must follow `/ai-content-safety` workflow.
