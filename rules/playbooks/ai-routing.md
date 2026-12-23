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
1. **Qwen3 Coder 480B A35B** (free) — strongest for structured JSON output
2. **gpt-oss-120b** (free) — strong general knowledge for medical content
3. **GLM 4.5 Air** (free) — decent reasoning fallback
4. **Llama 3.3 70B Instruct** (free) — solid text generation

## Guardrails
- Do not use paid models in default project flows.
- Keep retry/fallback order explicit per endpoint.
- Enforce endpoint rate limits before model invocation.
- Normalize malformed model output before persisting.
- All AI outputs must pass Zod schema validation before storage.
- Medical content must follow `/ai-content-safety` workflow.
