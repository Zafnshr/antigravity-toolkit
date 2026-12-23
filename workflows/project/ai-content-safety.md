---
description: Hallucination reduction pipeline for AI-generated medical content
---

## When to Use
Apply this workflow whenever generating medical questions, explanations, study summaries, or any content that students rely on for exam preparation.

## Structured Output Schema
All AI-generated content MUST use structured JSON:

```typescript
// Flash Quiz output schema
{
  question: string;          // The question stem
  options: string[];         // 4-5 answer options
  correct_index: number;     // Index of correct answer
  explanation: string;       // Why the correct answer is right
  source_sentence: string;   // Exact sentence from source material
  difficulty: 1 | 2 | 3;    // Easy / Medium / Hard
  topic_tags: string[];      // Medical topic classification
}

// Study Summary output schema
{
  title: string;
  key_concepts: { term: string; definition: string; }[];
  clinical_pearls: string[];
  common_mistakes: { mistake: string; correction: string; }[];
  source_references: string[];
}
```

## 3-Step Verification Pipeline

### Step 1: Generate with Source Context
```
System prompt:
You are a medical education content generator for El 3awatleya.
Generate content ONLY from the provided source material.
If the source does not contain enough information, say "INSUFFICIENT_SOURCE".
Do NOT add information from general medical knowledge.

Source material:
<PASTE SOURCE TEXT / PDF CONTENT>
```

### Step 2: Verify Against Source
After generation, programmatically verify:
1. Check if `source_sentence` exists verbatim in the source text
2. Check if `explanation` keywords appear in the source
3. Flag any content where verification fails

### Step 3: Regenerate or Flag
- If verification fails → regenerate with stricter constraints
- If regeneration also fails → flag for human review
- Never serve unverified medical content to students

## Zod Schema Enforcement
All AI responses MUST be parsed through Zod before persisting:

```typescript
import { z } from 'zod';

export const flashQuizSchema = z.object({
  question: z.string().min(10),
  options: z.array(z.string()).min(4).max(5),
  correct_index: z.number().int().min(0).max(4),
  explanation: z.string().min(20),
  source_sentence: z.string().min(5),
  difficulty: z.number().int().min(1).max(3),
  topic_tags: z.array(z.string()).min(1),
});
```

## AI Provider Guardrails
- Use `temperature: 0.3` for factual medical content (lower = less creative = fewer hallucinations).
  *Note:* **Qwen 3.6 Plus uses an always-on chain-of-thought** (cannot be toggled off) which means it naturally reasons through medical data before outputting JSON, inherently reducing hallucinations.
- For **GPT-5.4**, utilize its parameters to control verbosity and reasoning to enforce strict adherence to the source PDFs when generating El 3awatleya study guides.
- Use `temperature: 0.7` only for study tips and motivational content
- Always include `response_format: { type: "json_object" }` when available
- Enforce token limits to prevent rambling explanations

## Red Flags to Watch
- Explanation contradicts correct answer
- Source sentence not found in original text
- Medical terminology inconsistencies
- Overly confident claims without source backing
- Mixing content from different source materials
