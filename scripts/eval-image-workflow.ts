import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import {
  buildConceptImages,
  type ImageMode,
  type ImageSearchTermHint,
} from "../src/lib/server/notes/image-planner";
import { DEFAULT_GROQ_VISION_MODEL, callGroqVision } from "../src/lib/ai/groq";

type ConceptFixture = {
  title: string;
  toc: string[];
  markdown: string;
  points: string[];
};

type ModeEvaluation = {
  mode: ImageMode;
  selected: number;
  avgRelevance: number;
  visionKept: number;
  visionRejected: number;
  visionKeepRate: number;
  providers: Record<string, number>;
  audit: Record<string, unknown>;
  images: Array<{
    alt: string;
    provider: string;
    relevanceScore: number | null;
    urlKind: "http" | "data";
    httpStatus: number | null;
    contentType: string | null;
  }>;
};

function loadLocalEnvForScript() {
  const envPath = resolve(process.cwd(), ".env.local");
  if (!existsSync(envPath)) {
    return;
  }

  const raw = readFileSync(envPath, "utf8");
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) {
      continue;
    }
    const separator = trimmed.indexOf("=");
    if (separator <= 0) {
      continue;
    }
    const key = trimmed.slice(0, separator).trim();
    const value = trimmed
      .slice(separator + 1)
      .trim()
      .replace(/^['"]|['"]$/g, "");
    if (!key) {
      continue;
    }
    if (!(key in process.env)) {
      process.env[key] = value;
    }
  }
}

function normalizeSignature(value: string) {
  return value
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, " ")
    .trim()
    .split(/\s+/)
    .slice(0, 8)
    .join("-");
}

function tokenize(value: string) {
  return value
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, " ")
    .split(/\s+/)
    .map((token) => token.trim())
    .filter((token) => token.length >= 4);
}

function extractJsonObjectCandidate(raw: string) {
  const fencedMatch = raw.match(/```(?:json)?\s*([\s\S]*?)```/i);
  const candidate = fencedMatch?.[1] ?? raw;
  const firstBrace = candidate.indexOf("{");
  const lastBrace = candidate.lastIndexOf("}");
  if (firstBrace < 0 || lastBrace <= firstBrace) {
    throw new Error("No JSON object found in vision response");
  }
  return candidate.slice(firstBrace, lastBrace + 1);
}

function filenameHints(imageUrl: string, sourceUrl: string) {
  const seed = `${imageUrl} ${sourceUrl}`;
  return seed
    .split(/[/?#._\-=&]+/g)
    .map((token) => token.trim().toLowerCase())
    .filter((token) => token.length >= 3)
    .slice(0, 12);
}

async function validateWithVision(args: {
  apiKey: string;
  conceptTitle: string;
  conceptMarkdown: string;
  pointSignature: string;
  pointText?: string;
  image: {
    alt: string;
    url: string;
    sourceLabel: string;
    sourceUrl: string;
  };
}) {
  const hints = filenameHints(args.image.url, args.image.sourceUrl);
  const prompt = [
    "You are validating whether a web image is truly relevant to a medical study concept.",
    "Inspect the provided image visually and decide strict relevance.",
    "",
    "Return strict JSON only:",
    '{ "relevant": boolean, "confidence": number, "reason": string }',
    "",
    "Decision rules:",
    "- relevant=true only if the visual content directly matches the concept point.",
    "- relevant=false when the image is generic, decorative, mismatched, or about a different condition/topic.",
    `Concept title: ${args.conceptTitle}`,
    `Concept target point: ${args.pointText ?? "unknown"}`,
    `Concept point signature: ${args.pointSignature || "unknown"}`,
    `Image alt text: ${args.image.alt}`,
    `Image source label: ${args.image.sourceLabel}`,
    `Image filename/source hints: ${hints.join(", ") || "none"}`,
    "Concept markdown excerpt:",
    args.conceptMarkdown.slice(0, 2000),
  ].join("\n");

  try {
    const result = await callGroqVision({
      apiKey: args.apiKey,
      model: DEFAULT_GROQ_VISION_MODEL,
      prompt,
      images: [{ imageUrl: args.image.url }],
      maxOutputTokens: 260,
      temperature: 0.1,
    });

    const parsed = JSON.parse(extractJsonObjectCandidate(result.result)) as {
      relevant?: unknown;
      confidence?: unknown;
      reason?: unknown;
    };

    const relevant = parsed.relevant === true;
    const confidenceRaw = Number(parsed.confidence);
    const confidence = Number.isFinite(confidenceRaw)
      ? Math.max(0, Math.min(1, confidenceRaw))
      : 0.5;

    const pointTokens = tokenize(`${args.pointText ?? ""} ${args.pointSignature}`);
    const imageTokens = new Set(tokenize(`${args.image.alt} ${args.image.sourceLabel} ${hints.join(" ")}`));
    const lexicalOverlap = pointTokens.filter((token) => imageTokens.has(token)).length;
    const lexicalGate = pointTokens.length < 2 || lexicalOverlap >= 1 || confidence >= 0.82;

    return relevant && confidence >= 0.58 && lexicalGate;
  } catch {
    return false;
  }
}

function buildSearchHints(points: string[]): ImageSearchTermHint[] {
  return points.map((point) => {
    const clean = point.replace(/\s+/g, " ").trim();
    const signature = normalizeSignature(clean);
    return {
      pointSignature: signature,
      pointText: clean,
      searchTerms: [
        `A detailed, labeled schematic 2D vector medical diagram of ${clean}, simplified non-realistic graphic art style.`,
        `A detailed, labeled cel-shaded 3D medical illustration of ${clean}, clear anatomical schematic, stylized digital render.`,
        `${clean} medical illustration diagram`,
      ],
      mustInclude: clean
        .toLowerCase()
        .replace(/[^a-z0-9\s]/g, " ")
        .split(/\s+/)
        .filter((token) => token.length >= 4)
        .slice(0, 4),
    };
  });
}

async function probeImage(
  url: string,
): Promise<{ status: number | null; contentType: string | null }> {
  if (url.startsWith("data:image/")) {
    return { status: null, contentType: "data:image" };
  }

  try {
    const response = await fetch(url, {
      method: "GET",
      headers: {
        Range: "bytes=0-0",
      },
      cache: "no-store",
    });
    return {
      status: response.status,
      contentType: response.headers.get("content-type"),
    };
  } catch {
    return { status: null, contentType: null };
  }
}

async function evaluateMode(fixture: ConceptFixture, mode: ImageMode): Promise<ModeEvaluation> {
  const result = await buildConceptImages({
    conceptTitle: fixture.title,
    conceptMarkdown: fixture.markdown,
    conceptIndex: 0,
    toc: fixture.toc,
    imageMode: mode,
    imageSearchTerms: buildSearchHints(fixture.points),
  });

  const providers: Record<string, number> = {};
  for (const image of result.images) {
    providers[image.provider] = (providers[image.provider] ?? 0) + 1;
  }

  const imageRows: ModeEvaluation["images"] = [];
  const apiKey = process.env.GROQ_API_KEY ?? process.env.OPENAI_API_KEY ?? "";
  let visionKept = 0;
  let visionRejected = 0;
  for (const image of result.images) {
    const probe = await probeImage(image.url);
    let keepByVision = image.provider === "generated";
    if (!image.url.startsWith("data:image/") && (image.provider === "istock" || image.provider === "dreamstime")) {
      if (apiKey) {
        keepByVision = await validateWithVision({
          apiKey,
          conceptTitle: fixture.title,
          conceptMarkdown: fixture.markdown,
          pointSignature: image.pointSignature,
          pointText: image.pointText,
          image: {
            alt: image.alt,
            url: image.url,
            sourceLabel: image.sourceLabel,
            sourceUrl: image.sourceUrl,
          },
        });
      } else {
        keepByVision = false;
      }
    }

    if (keepByVision) {
      visionKept += 1;
    } else {
      visionRejected += 1;
    }

    imageRows.push({
      alt: image.alt,
      provider: image.provider,
      relevanceScore: image.relevanceScore ?? null,
      urlKind: image.url.startsWith("data:image/") ? "data" : "http",
      httpStatus: probe.status,
      contentType: probe.contentType,
    });
  }

  const relevanceValues = result.images
    .map((image) => image.relevanceScore ?? 0)
    .filter((value) => Number.isFinite(value) && value > 0);
  const avgRelevance =
    relevanceValues.length > 0
      ? Number(
          (relevanceValues.reduce((sum, value) => sum + value, 0) / relevanceValues.length).toFixed(
            3,
          ),
        )
      : 0;

  return {
    mode,
    selected: result.images.length,
    avgRelevance,
    visionKept,
    visionRejected,
    visionKeepRate: result.images.length > 0 ? Number((visionKept / result.images.length).toFixed(3)) : 0,
    providers,
    audit: result.plannerAudit as Record<string, unknown>,
    images: imageRows,
  };
}

const fixtures: ConceptFixture[] = [
  {
    title: "Cardiac Conduction Pathway",
    toc: ["Cardiac Conduction Pathway", "Electrophysiology"],
    markdown: [
      "### Cardiac Conduction Pathway",
      "- Sinoatrial node impulse initiation and spread through atrial tissue.",
      "- Atrioventricular node delay and bundle branch propagation.",
      "- Purkinje fiber network distribution across ventricles.",
      "",
      "| Segment | Primary role |",
      "|---|---|",
      "| SA node | Pacemaker initiation |",
      "| AV node | Conduction delay |",
      "| Purkinje fibers | Rapid ventricular activation |",
    ].join("\n"),
    points: [
      "Sinoatrial node impulse initiation and spread through atrial tissue",
      "Atrioventricular node delay and bundle branch propagation",
      "Purkinje fiber network distribution across ventricles",
    ],
  },
  {
    title: "Nephron Filtration Interface",
    toc: ["Nephron Filtration Interface", "Renal Histology"],
    markdown: [
      "### Nephron Filtration Interface",
      "- Glomerular capillary loop and endothelial fenestrations.",
      "- Basement membrane trilaminar barrier selectivity.",
      "- Podocyte slit diaphragm architecture and filtrate pathway.",
      "",
      "| Layer | Functional role |",
      "|---|---|",
      "| Endothelium | Initial filtration barrier |",
      "| Basement membrane | Size and charge selectivity |",
      "| Podocyte slit | Final filtration slit control |",
    ].join("\n"),
    points: [
      "Glomerular capillary loop and endothelial fenestrations",
      "Basement membrane trilaminar barrier selectivity",
      "Podocyte slit diaphragm architecture and filtrate pathway",
    ],
  },
];

async function main() {
  loadLocalEnvForScript();

  const output: Array<{
    concept: string;
    web: ModeEvaluation;
    ai: ModeEvaluation;
  }> = [];

  for (const fixture of fixtures) {
    const web = await evaluateMode(fixture, "web");
    const ai = await evaluateMode(fixture, "ai");
    output.push({
      concept: fixture.title,
      web,
      ai,
    });
  }

  const aggregate = output.flatMap((item) => [item.web, item.ai]);
  const keepRate =
    aggregate.length > 0
      ? aggregate.reduce((sum, item) => sum + item.visionKeepRate, 0) / aggregate.length
      : 0;
  const normalizedRelevance =
    aggregate.length > 0
      ? aggregate.reduce((sum, item) => sum + Math.min(1, item.avgRelevance / 3), 0) / aggregate.length
      : 0;
  const qualityScore = Number((keepRate * 0.65 + normalizedRelevance * 0.35).toFixed(3));

  output.push({
    concept: "OVERALL_SCORE",
    web: {
      mode: "web",
      selected: aggregate.reduce((sum, item) => sum + item.selected, 0),
      avgRelevance: Number((normalizedRelevance * 3).toFixed(3)),
      visionKept: aggregate.reduce((sum, item) => sum + item.visionKept, 0),
      visionRejected: aggregate.reduce((sum, item) => sum + item.visionRejected, 0),
      visionKeepRate: Number(keepRate.toFixed(3)),
      providers: {},
      audit: { qualityScore },
      images: [],
    },
    ai: {
      mode: "ai",
      selected: 0,
      avgRelevance: 0,
      visionKept: 0,
      visionRejected: 0,
      visionKeepRate: 0,
      providers: {},
      audit: {},
      images: [],
    },
  });

  console.log(JSON.stringify(output, null, 2));
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
