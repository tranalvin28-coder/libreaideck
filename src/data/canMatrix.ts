import autoModels from "./autoModels.json";
export interface HardwareSpec {
  slug: string;
  name: string;
  shortName: string;
  vramGB: number;
  usableGB: number;
  bandwidthGBs: number;
  os: "cuda" | "mac" | "cpu";
  amazonQuery: string;
  archNote: string;
  bottleneckNote: string;
  tuningTip: string;
  neighbors: string[];
}

export interface ModelSpec {
  slug: string;
  name: string;
  shortName: string;
  paramsB: number;
  activeParamsB?: number;
  kvPer1kGB: number;
  /** Text encoder size for image models; defaults to DEFAULT_ENCODER_GB */
  encoderGB?: number;
  type: "llm" | "img" | "vid";
  cudaOnly: boolean;
  ollamaCmd: string;
  mlxCmd?: string;
  family: string;
  useCase: string;
  quantNote: string;
}

export const GOLDEN_SLUGS = new Set<string>([
  // --- RADAR 2026 BATCH 1 (HIGH-DEMAND GGUF PAIRS) ---
  "rtx-4060-8gb-run-qwen-3-5-4b",
  "macbook-air-8gb-run-qwen-3-5-4b",
  "cpu-only-16gb-ram-run-qwen-3-5-4b",
  "macbook-air-8gb-run-gemma-4-e2b",
  "cpu-only-16gb-ram-run-gemma-4-e2b",
  "rtx-4060-8gb-run-gemma-4-e4b",
  "rtx-5060-8gb-run-gemma-4-e4b",
  "macbook-air-8gb-run-gemma-4-e4b",
  "rtx-4060-8gb-run-qwen-3-vl-8b",
  "rtx-3060-12gb-run-qwen-3-vl-8b",
  "macbook-16gb-run-qwen-3-vl-8b",
  "rtx-4060-8gb-run-ornith-1-5-9b",
  "rtx-3060-12gb-run-ornith-1-5-9b",
  "rtx-4060-8gb-run-qwen-image-2-1-turbo",
  "rtx-3060-12gb-run-qwen-image-2-1-turbo",
  "rtx-5060-8gb-run-qwen-image-2-1-turbo",
  "rtx-4060-ti-16gb-run-qwen-3-8-27b",
  "rtx-5070-ti-16gb-run-qwen-3-8-27b",
  "rtx-4090-24gb-run-qwen-3-8-27b",
  "macbook-pro-24gb-run-qwen-3-8-27b",
  "rtx-4090-24gb-run-inkling-2-mini",
  "rtx-5090-32gb-run-inkling-2-mini",
  // --- 2026 BREAKOUT MODELS (18 HIGH-INTENT PAIRS) ---
  // Qwen 3.5 9B (7)
  "rtx-3060-12gb-run-qwen-3-5-9b",
  "rtx-4060-8gb-run-qwen-3-5-9b",
  "rtx-5060-8gb-run-qwen-3-5-9b",
  "rtx-4070-12gb-run-qwen-3-5-9b",
  "macbook-air-8gb-run-qwen-3-5-9b",
  "macbook-16gb-run-qwen-3-5-9b",
  "cpu-only-16gb-ram-run-qwen-3-5-9b",
  // Gemma 4 12B (6)
  "rtx-3060-12gb-run-gemma-4-12b",
  "rtx-4060-8gb-run-gemma-4-12b",
  "rtx-4060-ti-16gb-run-gemma-4-12b",
  "rtx-4070-12gb-run-gemma-4-12b",
  "macbook-16gb-run-gemma-4-12b",
  "macbook-pro-24gb-run-gemma-4-12b",
  // Qwen 3.6 35B-A3B MoE (5)
  "rtx-3090-24gb-run-qwen-3-6-35b-a3b",
  "rtx-4090-24gb-run-qwen-3-6-35b-a3b",
  "rtx-4060-ti-16gb-run-qwen-3-6-35b-a3b",
  "rtx-3060-12gb-run-qwen-3-6-35b-a3b",
  "macbook-pro-24gb-run-qwen-3-6-35b-a3b",

  // --- EXISTING 58 GOLDEN PAIRS ---
  // RTX 3060 12GB (8)
  "rtx-3060-12gb-run-deepseek-r1-7b",
  "rtx-3060-12gb-run-deepseek-r1-14b",
  "rtx-3060-12gb-run-deepseek-r1-32b",
  "rtx-3060-12gb-run-qwen-2-5-14b",
  "rtx-3060-12gb-run-flux-1-schnell",
  "rtx-3060-12gb-run-flux-1-dev",
  "rtx-3060-12gb-run-wan-2-2-1-3b",
  "rtx-3060-12gb-run-wan-2-2-14b",
  // RTX 4060 8GB (8)
  "rtx-4060-8gb-run-deepseek-r1-7b",
  "rtx-4060-8gb-run-deepseek-r1-8b",
  "rtx-4060-8gb-run-deepseek-r1-14b",
  "rtx-4060-8gb-run-qwen-2-5-7b",
  "rtx-4060-8gb-run-llama-3-1-8b",
  "rtx-4060-8gb-run-flux-1-schnell",
  "rtx-4060-8gb-run-flux-1-dev",
  "rtx-4060-8gb-run-wan-2-2-1-3b",
  // RTX 4060 Ti 16GB (5)
  "rtx-4060-ti-16gb-run-deepseek-r1-14b",
  "rtx-4060-ti-16gb-run-deepseek-r1-32b",
  "rtx-4060-ti-16gb-run-qwen-2-5-14b",
  "rtx-4060-ti-16gb-run-flux-1-dev",
  "rtx-4060-ti-16gb-run-wan-2-2-14b",
  // RTX 4070 12GB (4)
  "rtx-4070-12gb-run-deepseek-r1-14b",
  "rtx-4070-12gb-run-qwen-2-5-14b",
  "rtx-4070-12gb-run-flux-1-dev",
  "rtx-4070-12gb-run-wan-2-2-1-3b",
  // RTX 5060 8GB (5)
  "rtx-5060-8gb-run-deepseek-r1-7b",
  "rtx-5060-8gb-run-deepseek-r1-14b",
  "rtx-5060-8gb-run-qwen-2-5-7b",
  "rtx-5060-8gb-run-flux-1-schnell",
  "rtx-5060-8gb-run-wan-2-2-1-3b",
  // RTX 3090 24GB (6)
  "rtx-3090-24gb-run-deepseek-r1-32b",
  "rtx-3090-24gb-run-deepseek-r1-70b",
  "rtx-3090-24gb-run-qwen-2-5-32b",
  "rtx-3090-24gb-run-llama-3-3-70b",
  "rtx-3090-24gb-run-flux-1-dev",
  "rtx-3090-24gb-run-wan-2-2-14b",
  // RTX 4090 24GB (5)
  "rtx-4090-24gb-run-deepseek-r1-32b",
  "rtx-4090-24gb-run-deepseek-r1-70b",
  "rtx-4090-24gb-run-qwen-2-5-32b",
  "rtx-4090-24gb-run-flux-1-dev",
  "rtx-4090-24gb-run-wan-2-2-14b",
  // MacBook Air 8GB (5)
  "macbook-air-8gb-run-deepseek-r1-7b",
  "macbook-air-8gb-run-deepseek-r1-8b",
  "macbook-air-8gb-run-deepseek-r1-14b",
  "macbook-air-8gb-run-qwen-2-5-7b",
  "macbook-air-8gb-run-llama-3-1-8b",
  // MacBook 16GB (5)
  "macbook-16gb-run-deepseek-r1-7b",
  "macbook-16gb-run-deepseek-r1-14b",
  "macbook-16gb-run-qwen-2-5-14b",
  "macbook-16gb-run-llama-3-1-8b",
  "macbook-16gb-run-flux-1-schnell",
  // MacBook Pro 24GB (4)
  "macbook-pro-24gb-run-deepseek-r1-14b",
  "macbook-pro-24gb-run-deepseek-r1-32b",
  "macbook-pro-24gb-run-qwen-2-5-32b",
  "macbook-pro-24gb-run-flux-1-dev",
  // CPU-Only 16GB RAM (3)
  "cpu-only-16gb-ram-run-deepseek-r1-7b",
  "cpu-only-16gb-ram-run-qwen-2-5-7b",
  "cpu-only-16gb-ram-run-llama-3-1-8b",
  // --- DEC 2026 EXPANSION: RTX 50-series, RTX 3080, Gemma 4 31B/26B, GPT-OSS-20B, Qwen 3.6 27B ---
  "rtx-5060-ti-16gb-run-qwen-3-5-9b",
  "rtx-5060-ti-16gb-run-gemma-4-12b",
  "rtx-5060-ti-16gb-run-gpt-oss-20b",
  "rtx-5060-ti-16gb-run-gemma-4-26b-a4b",
  "rtx-5060-ti-16gb-run-deepseek-r1-14b",
  "rtx-5060-ti-16gb-run-qwen-3-6-35b-a3b",
  "rtx-5060-ti-16gb-run-flux-1-dev",
  "rtx-5070-12gb-run-qwen-3-5-9b",
  "rtx-5070-12gb-run-gemma-4-12b",
  "rtx-5070-12gb-run-gpt-oss-20b",
  "rtx-5070-12gb-run-deepseek-r1-14b",
  "rtx-5070-12gb-run-flux-1-dev",
  "rtx-5070-ti-16gb-run-gpt-oss-20b",
  "rtx-5070-ti-16gb-run-gemma-4-26b-a4b",
  "rtx-5070-ti-16gb-run-qwen-3-6-27b",
  "rtx-5070-ti-16gb-run-deepseek-r1-14b",
  "rtx-5070-ti-16gb-run-flux-1-dev",
  "rtx-5090-32gb-run-qwen-3-6-35b-a3b",
  "rtx-5090-32gb-run-gemma-4-31b",
  "rtx-5090-32gb-run-qwen-3-6-27b",
  "rtx-5090-32gb-run-deepseek-r1-32b",
  "rtx-5090-32gb-run-deepseek-r1-70b",
  "rtx-5090-32gb-run-llama-3-3-70b",
  "rtx-5090-32gb-run-wan-2-2-14b",
  "rtx-5090-32gb-run-flux-1-dev",
  "rtx-3080-10gb-run-qwen-3-5-9b",
  "rtx-3080-10gb-run-gemma-4-12b",
  "rtx-3080-10gb-run-deepseek-r1-14b",
  "rtx-3080-10gb-run-llama-3-1-8b",
  "rtx-3060-12gb-run-gpt-oss-20b",
  "rtx-4060-8gb-run-gpt-oss-20b",
  "rtx-4060-ti-16gb-run-gpt-oss-20b",
  "rtx-4060-ti-16gb-run-gemma-4-26b-a4b",
  "rtx-3090-24gb-run-gemma-4-31b",
  "rtx-3090-24gb-run-gemma-4-26b-a4b",
  "rtx-3090-24gb-run-qwen-3-6-27b",
  "rtx-3090-24gb-run-gpt-oss-20b",
  "rtx-4090-24gb-run-gemma-4-31b",
  "rtx-4090-24gb-run-gemma-4-26b-a4b",
  "rtx-4090-24gb-run-qwen-3-6-27b",
  "rtx-4090-24gb-run-gpt-oss-20b",
  "macbook-16gb-run-gpt-oss-20b",
  "macbook-pro-24gb-run-gemma-4-26b-a4b",
  "macbook-pro-24gb-run-gpt-oss-20b",
  "macbook-pro-24gb-run-qwen-3-6-27b",
  // Qwen4 35B-A3B MoE (Dec 2026)
  "rtx-3090-24gb-run-qwen-4-35b-a3b",
  "rtx-4090-24gb-run-qwen-4-35b-a3b",
  "rtx-5090-32gb-run-qwen-4-35b-a3b",
  "rtx-4060-ti-16gb-run-qwen-4-35b-a3b",
  "rtx-5060-ti-16gb-run-qwen-4-35b-a3b",
  "rtx-3060-12gb-run-qwen-4-35b-a3b",
  "macbook-pro-24gb-run-qwen-4-35b-a3b",
  // Nanbeige4.3 3B (Dec 2026)
  "rtx-4060-8gb-run-nanbeige-4-3-3b",
  "rtx-5060-8gb-run-nanbeige-4-3-3b",
  "rtx-3060-12gb-run-nanbeige-4-3-3b",
  "macbook-air-8gb-run-nanbeige-4-3-3b",
  "macbook-16gb-run-nanbeige-4-3-3b",
  "cpu-only-16gb-ram-run-nanbeige-4-3-3b",
  // Ideogram 4.6 Dev 9.3B image (Dec 2026)
  "rtx-3060-12gb-run-ideogram-4-6-dev",
  "rtx-4060-8gb-run-ideogram-4-6-dev",
  "rtx-4070-12gb-run-ideogram-4-6-dev",
  "rtx-4060-ti-16gb-run-ideogram-4-6-dev",
  "rtx-5060-ti-16gb-run-ideogram-4-6-dev",
  "rtx-3090-24gb-run-ideogram-4-6-dev",
  "rtx-4090-24gb-run-ideogram-4-6-dev",
  // Mistral 5 Nano 95B-A7B MoE (Dec 2026)
  "rtx-4060-ti-16gb-run-mistral-5-nano",
  "rtx-3090-24gb-run-mistral-5-nano",
  "rtx-4090-24gb-run-mistral-5-nano",
  "rtx-5090-32gb-run-mistral-5-nano",
  "macbook-pro-24gb-run-mistral-5-nano",
  // Muse Glimmer 1.5 30B dense (Dec 2026)
  "rtx-3060-12gb-run-muse-glimmer-1-5-30b",
  "rtx-4060-ti-16gb-run-muse-glimmer-1-5-30b",
  "rtx-5060-ti-16gb-run-muse-glimmer-1-5-30b",
  "rtx-3090-24gb-run-muse-glimmer-1-5-30b",
  "rtx-4090-24gb-run-muse-glimmer-1-5-30b",
  "rtx-5090-32gb-run-muse-glimmer-1-5-30b",
  "macbook-pro-24gb-run-muse-glimmer-1-5-30b",
  // --- EVERGREEN + BIG-MEMORY HARDWARE (2026-12-20) ---
  "rtx-3090-24gb-run-gpt-oss-120b",
  "rtx-5090-32gb-run-gpt-oss-120b",
  "dual-rtx-3090-48gb-run-gpt-oss-120b",
  "mac-studio-128gb-run-gpt-oss-120b",
  "dgx-spark-128gb-run-gpt-oss-120b",
  "rtx-3060-12gb-run-qwen-3-30b-a3b",
  "rtx-4060-ti-16gb-run-qwen-3-30b-a3b",
  "rtx-5060-ti-16gb-run-qwen-3-30b-a3b",
  "rtx-3090-24gb-run-qwen-3-30b-a3b",
  "rtx-4090-24gb-run-qwen-3-30b-a3b",
  "macbook-pro-24gb-run-qwen-3-30b-a3b",
  "macbook-16gb-run-qwen-3-30b-a3b",
  "rtx-4060-ti-16gb-run-qwen-3-coder-30b-a3b",
  "rtx-3090-24gb-run-qwen-3-coder-30b-a3b",
  "rtx-4090-24gb-run-qwen-3-coder-30b-a3b",
  "rtx-5090-32gb-run-qwen-3-coder-30b-a3b",
  "macbook-pro-24gb-run-qwen-3-coder-30b-a3b",
  "rtx-3090-24gb-run-qwen-3-32b",
  "rtx-4090-24gb-run-qwen-3-32b",
  "rtx-5090-32gb-run-qwen-3-32b",
  "rtx-4060-ti-16gb-run-qwen-3-32b",
  "rtx-3060-12gb-run-qwen-3-14b",
  "rtx-4060-8gb-run-qwen-3-14b",
  "rtx-4060-ti-16gb-run-qwen-3-14b",
  "macbook-16gb-run-qwen-3-14b",
  "rtx-4060-8gb-run-qwen-3-8b",
  "rtx-3060-12gb-run-qwen-3-8b",
  "macbook-air-8gb-run-qwen-3-8b",
  "macbook-16gb-run-qwen-3-8b",
  "mac-studio-128gb-run-qwen-3-235b-a22b",
  "mac-studio-512gb-run-qwen-3-235b-a22b",
  "dual-rtx-3090-48gb-run-qwen-3-235b-a22b",
  "mac-studio-512gb-run-deepseek-r1-671b",
  "rtx-4090-24gb-run-deepseek-r1-671b",
  "rtx-3090-24gb-run-deepseek-r1-671b",
  "mac-studio-128gb-run-deepseek-r1-671b",
  "mac-studio-512gb-run-deepseek-v3-671b",
  "rtx-4090-24gb-run-deepseek-v3-671b",
  "rtx-3090-24gb-run-llama-3-1-70b",
  "rtx-4090-24gb-run-llama-3-1-70b",
  "dual-rtx-3090-48gb-run-llama-3-1-70b",
  "mac-studio-64gb-run-llama-3-1-70b",
  "rtx-5090-32gb-run-llama-3-1-70b",
  "dual-rtx-3090-48gb-run-llama-3-3-70b",
  "mac-studio-64gb-run-llama-3-3-70b",
  "dgx-spark-128gb-run-llama-3-3-70b",
  "rtx-5090-32gb-run-llama-3-3-70b",
  "dual-rtx-3090-48gb-run-deepseek-r1-70b",
  "mac-studio-64gb-run-deepseek-r1-70b",
  "mac-studio-512gb-run-llama-3-1-405b",
  "rtx-3090-24gb-run-llama-4-scout",
  "rtx-4090-24gb-run-llama-4-scout",
  "mac-studio-128gb-run-llama-4-scout",
  "dgx-spark-128gb-run-llama-4-scout",
  "mac-studio-512gb-run-llama-4-maverick",
  "rtx-4060-8gb-run-llama-3-2-3b",
  "macbook-air-8gb-run-llama-3-2-3b",
  "cpu-only-16gb-ram-run-llama-3-2-3b",
  "rtx-4060-8gb-run-mistral-7b",
  "macbook-air-8gb-run-mistral-7b",
  "cpu-only-16gb-ram-run-mistral-7b",
  "rtx-3060-12gb-run-mistral-nemo-12b",
  "rtx-4060-8gb-run-mistral-nemo-12b",
  "macbook-16gb-run-mistral-nemo-12b",
  "rtx-3060-12gb-run-gemma-3-12b",
  "rtx-4060-8gb-run-gemma-3-12b",
  "macbook-16gb-run-gemma-3-12b",
  "rtx-4060-8gb-run-gemma-3-4b",
  "macbook-air-8gb-run-gemma-3-4b",
  "cpu-only-16gb-ram-run-gemma-3-4b",
  "macbook-air-8gb-run-phi-4-mini",
  "cpu-only-16gb-ram-run-phi-4-mini",
  "mac-studio-512gb-run-kimi-k2",
  "mac-studio-128gb-run-glm-4-5-air",
  "dgx-spark-128gb-run-glm-4-5-air",
  "rtx-3090-24gb-run-glm-4-5-air",
  "rtx-4060-8gb-run-sdxl",
  "rtx-3060-12gb-run-sdxl",
  "macbook-16gb-run-sdxl",
  "macbook-air-8gb-run-sdxl",
  "rtx-3090-24gb-run-flux-2-dev",
  "rtx-4090-24gb-run-flux-2-dev",
  "rtx-5090-32gb-run-flux-2-dev",
  "rtx-4060-ti-16gb-run-flux-2-dev",
  "rtx-3090-24gb-run-qwen-image",
  "rtx-4060-ti-16gb-run-qwen-image",
  "rtx-3060-12gb-run-qwen-image",
  "mac-studio-64gb-run-mistral-5-nano",
  "mac-studio-128gb-run-mistral-5-nano",
  "dgx-spark-128gb-run-mistral-5-nano",
  "mac-studio-128gb-run-qwen-3-8-flash-next",
  "mac-studio-512gb-run-qwen-3-8-flash-next",
]);

for (const m of ((autoModels as any).models ?? []) as Array<{ slug: string; golden?: string[] }>) {
  for (const hw of m.golden ?? []) GOLDEN_SLUGS.add(`${hw}-run-${m.slug}`);
}

// Dec 24, 2026 (Claude SEO programmatic audit): /can/ pages were ~6% unique text (template with names and numbers swapped).
// Only the pairs Google actually showed in search (Search Console, 6 months) keep a page; every other pair links to the
// model's VRAM page and its old URL 301s there. New models no longer get /can/ pages (GOLDEN_PER_MODEL = 0 in the pipeline).
export const CAN_KEEP = new Set<string>([
  "rtx-3060-12gb-run-qwen-3-6-35b-a3b",
  "rtx-4060-8gb-run-qwen-3-5-9b",
  "cpu-only-16gb-ram-run-qwen-3-5-9b",
  "rtx-5070-12gb-run-flux-1-dev",
  "macbook-pro-24gb-run-qwen-3-6-35b-a3b",
  "rtx-3090-24gb-run-wan-2-2-14b",
  "rtx-3080-10gb-run-qwen-3-5-9b",
  "cpu-only-16gb-ram-run-qwen-2-5-7b",
  "rtx-5060-8gb-run-gemma-4-e4b",
  "rtx-5060-8gb-run-qwen-image-2-1-turbo",
  "rtx-5060-8gb-run-wan-2-2-1-3b",
  "rtx-4090-24gb-run-wan-2-2-14b",
  "rtx-4060-ti-16gb-run-qwen-3-6-35b-a3b",
  "rtx-5070-ti-16gb-run-qwen-3-6-27b",
  "rtx-3080-10gb-run-deepseek-r1-14b",
  "rtx-3090-24gb-run-qwen-2-5-32b",
  "macbook-pro-24gb-run-qwen-2-5-32b",
  "macbook-16gb-run-gpt-oss-20b",
  "cpu-only-16gb-ram-run-llama-3-1-8b",
  "rtx-5090-32gb-run-inkling-2-mini",
  "rtx-4060-8gb-run-flux-1-dev",
  "macbook-air-8gb-run-deepseek-r1-8b",
  "macbook-pro-24gb-run-deepseek-r1-32b",
  "rtx-5060-8gb-run-qwen-2-5-7b",
  "rtx-3080-10gb-run-llama-3-1-8b",
]);
for (const s of [...GOLDEN_SLUGS]) if (!CAN_KEEP.has(s)) GOLDEN_SLUGS.delete(s);

// Only golden pairs get a /can/ page (Dec 24, 2026): the other hardware x model pairs were noindex and are no longer built.
// Use canHref() for every link to a pair so a missing page links to the model's VRAM page instead.
export function canHref(hwSlug: string, modelSlug: string): string {
  return GOLDEN_SLUGS.has(`${hwSlug}-run-${modelSlug}`) ? `/can/${hwSlug}-run-${modelSlug}/` : `/vram-requirements/${modelSlug}/`;
}

export function isGoldenPair(hwSlug: string, modelSlug: string): boolean {
  return GOLDEN_SLUGS.has(`${hwSlug}-run-${modelSlug}`);
}

export const HARDWARE_LIST: HardwareSpec[] = [
  {
    slug: "rtx-3060-12gb",
    name: "RTX 3060 12GB",
    shortName: "RTX 3060 12GB",
    vramGB: 12,
    usableGB: 11.3,
    bandwidthGBs: 360,
    os: "cuda",
    amazonQuery: "RTX+3060+12GB+GPU",
    archNote: "192-bit GDDR6 bus with 12GB VRAM makes it the budget local AI sweet spot.",
    bottleneckNote: "360 GB/s bandwidth beats the newer RTX 4060 (272 GB/s) on 7B–14B token speed, while 12GB VRAM prevents OOM on 12B–14B Q4 models.",
    tuningTip: "Enable Flash Attention + Q8_0 KV Cache in Ollama to push 12B–14B models from 8K up to 16K context without spilling into system RAM.",
    neighbors: ["rtx-4060-8gb", "rtx-4070-12gb", "rtx-4060-ti-16gb"],
  },
  {
    slug: "rtx-4060-8gb",
    name: "RTX 4060 8GB",
    shortName: "RTX 4060 8GB",
    vramGB: 8,
    usableGB: 7.4,
    bandwidthGBs: 272,
    os: "cuda",
    amazonQuery: "RTX+4060+8GB+GPU",
    archNote: "Ada Lovelace FP8 support, but the 8GB VRAM cap forces Q4 quantization on 8B–9B models.",
    bottleneckNote: "The 128-bit bus (272 GB/s) and 7.4 GB usable VRAM ceiling mean any dense model above 9B parameters immediately spills over PCIe to slow system RAM.",
    tuningTip: "Keep Windows display apps closed (saves ~0.6 GB VRAM) and lock Ollama context to 4096–8192 tokens with Q8_0 KV Cache.",
    neighbors: ["rtx-5060-8gb", "rtx-3060-12gb", "rtx-4060-ti-16gb"],
  },
  {
    slug: "rtx-4060-ti-16gb",
    name: "RTX 4060 Ti 16GB",
    shortName: "RTX 4060 Ti 16GB",
    vramGB: 16,
    usableGB: 15.2,
    bandwidthGBs: 288,
    os: "cuda",
    amazonQuery: "RTX+4060+Ti+16GB+GPU",
    archNote: "16GB VRAM fits 12B–22B models and FLUX.1 cleanly, though 288 GB/s limits peak token speed.",
    bottleneckNote: "Capacity is its superpower: it runs Gemma 4 12B Q8, 14B Q5/Q6, and FLUX.1 FP8 without offloading, even though its 288 GB/s bus is slower per token than an RTX 3060 or 4070.",
    tuningTip: "Use Q5_K_M or Q6_K on 12B–14B models to maximize reasoning accuracy while staying safely under the 15.2 GB usable ceiling.",
    neighbors: ["rtx-3060-12gb", "rtx-4070-12gb", "rtx-3090-24gb"],
  },
  {
    slug: "rtx-4070-12gb",
    name: "RTX 4070 12GB",
    shortName: "RTX 4070 12GB",
    vramGB: 12,
    usableGB: 11.3,
    bandwidthGBs: 504,
    os: "cuda",
    amazonQuery: "RTX+4070+12GB+GPU",
    archNote: "504 GB/s GDDR6X bandwidth delivers ~40% faster token generation than the RTX 3060 12GB.",
    bottleneckNote: "You get fast interactive speeds on 7B–14B models, but the 12GB VRAM cap still blocks 32B–35B models from running fully on GPU.",
    tuningTip: "Pair Q4_K_M weights with OLLAMA_FLASH_ATTENTION=1 to keep 12B–14B reasoning models above 40 tokens/sec.",
    neighbors: ["rtx-3060-12gb", "rtx-4060-ti-16gb", "rtx-3090-24gb"],
  },
  {
    slug: "rtx-5060-8gb",
    name: "RTX 5060 8GB",
    shortName: "RTX 5060 8GB",
    vramGB: 8,
    usableGB: 7.4,
    bandwidthGBs: 448,
    os: "cuda",
    amazonQuery: "RTX+5060+8GB+GPU",
    archNote: "High GDDR7 bandwidth speeds up 7B–9B models, but 8GB VRAM still caps larger 12B–14B+ weights.",
    bottleneckNote: "448 GB/s GDDR7 makes 7B–9B models like Qwen 3.5 9B feel instantaneous, yet the hard 7.4 GB usable VRAM wall forces heavy PCIe offloading on 12B+ models.",
    tuningTip: "Stick to 7B–9B Q4_K_M models to stay 100% inside GDDR7; if testing 12B–14B, offload ~10–12 layers to CPU RAM.",
    neighbors: ["rtx-4060-8gb", "rtx-3060-12gb", "rtx-5060-ti-16gb"],
  },
  {
    slug: "rtx-3090-24gb",
    name: "RTX 3090 24GB",
    shortName: "RTX 3090 24GB",
    vramGB: 24,
    usableGB: 23.0,
    bandwidthGBs: 936,
    os: "cuda",
    amazonQuery: "RTX+3090+24GB+GPU",
    archNote: "936 GB/s bandwidth and 24GB VRAM handle 32B–35B Q4 reasoning/MoE models and video diffusion natively.",
    bottleneckNote: "Only 70B+ models exceed its 23 GB usable VRAM; everything from 7B to 35B-A3B MoE runs at blazing speed without CPU offload.",
    tuningTip: "For 32B–35B models with 16K–32K context, set OLLAMA_KV_CACHE_TYPE=q8_0 to save ~2–3 GB of VRAM with negligible quality loss.",
    neighbors: ["rtx-4060-ti-16gb", "rtx-4090-24gb", "macbook-pro-24gb"],
  },
  {
    slug: "rtx-4090-24gb",
    name: "RTX 4090 24GB",
    shortName: "RTX 4090 24GB",
    vramGB: 24,
    usableGB: 23.0,
    bandwidthGBs: 1008,
    os: "cuda",
    amazonQuery: "RTX+4090+24GB+GPU",
    archNote: "1,008 GB/s memory bandwidth and native FP8 Tensor Cores set the consumer benchmark.",
    bottleneckNote: "Compute and bandwidth are rarely the limit; only 70B+ parameter weights hit the 24GB VRAM ceiling.",
    tuningTip: "Use FP8 weights for FLUX.1 / Wan 2.2 and Q4_K_M + Flash Attention for 32B–35B MoE LLMs to maximize throughput.",
    neighbors: ["rtx-3090-24gb", "rtx-4070-12gb", "macbook-pro-24gb"],
  },
  {
    slug: "macbook-air-8gb",
    name: "MacBook Air 8GB (M1/M2/M3)",
    shortName: "MacBook Air 8GB",
    vramGB: 8,
    usableGB: 5.5,
    bandwidthGBs: 100,
    os: "mac",
    amazonQuery: "MacBook+Air+16GB+M3",
    archNote: "macOS reserves ~2.5GB of unified memory, leaving ~5.5GB usable before SSD swap thrashing begins.",
    bottleneckNote: "Once total footprint crosses ~5.5 GB, macOS starts swapping aggressively to the SSD—causing severe lag, thermal throttling, and extra SSD wear.",
    tuningTip: "Switch from GGUF/Ollama to Apple MLX (mlx-lm) for up to 1.5x–2.5x faster token speed on Apple Silicon, quit browser tabs, and cap context at 4096 tokens.",
    neighbors: ["macbook-16gb", "rtx-4060-8gb", "cpu-only-16gb-ram"],
  },
  {
    slug: "macbook-16gb",
    name: "MacBook 16GB Unified (M2/M3/M4)",
    shortName: "MacBook 16GB",
    vramGB: 16,
    usableGB: 12.5,
    bandwidthGBs: 100,
    os: "mac",
    amazonQuery: "MacBook+Pro+24GB+M4",
    archNote: "~12.5GB usable Metal/MLX memory runs 7B–14B Q4 models (including Gemma 4 12B & Qwen 3.5 9B) smoothly without swap lag.",
    bottleneckNote: "Capacity beats 8GB NVIDIA cards, but 100 GB/s (M2/M3) to 120 GB/s (M4) unified bandwidth means 12B–14B models generate at a steady reading pace (~10–15 tok/s) rather than discrete GPU speeds.",
    tuningTip: "Prefer Apple MLX (mlx-lm or Ollama :mlx tags) over standard GGUF on macOS for lower overhead and faster prompt processing.",
    neighbors: ["macbook-air-8gb", "macbook-pro-24gb", "rtx-3060-12gb"],
  },
  {
    slug: "macbook-pro-24gb",
    name: "MacBook Pro 24GB (M4 Pro)",
    shortName: "MacBook Pro 24GB",
    vramGB: 24,
    usableGB: 19.5,
    bandwidthGBs: 273,
    os: "mac",
    amazonQuery: "MacBook+Pro+M4+Pro+24GB",
    archNote: "273 GB/s unified memory bandwidth and ~19.5GB usable ceiling rival mid-range discrete GPUs.",
    bottleneckNote: "Can load 12B–32B models that crash 12GB–16GB NVIDIA cards, though 273 GB/s bandwidth is roughly 3.4x slower than an RTX 3090 on dense models.",
    tuningTip: "Use Apple MLX for best speed. For 32B–35B Q4 models (~20–22 GB), raise the Metal wired limit temporarily: sudo sysctl iogpu.wired_limit_mb=20480",
    neighbors: ["macbook-16gb", "rtx-4060-ti-16gb", "rtx-3090-24gb"],
  },
  {
    slug: "cpu-only-16gb-ram",
    name: "CPU-Only PC (16GB DDR4/DDR5 RAM)",
    shortName: "CPU-Only 16GB RAM",
    vramGB: 0,
    usableGB: 11.5,
    bandwidthGBs: 55,
    os: "cpu",
    amazonQuery: "RTX+3060+12GB+GPU",
    archNote: "System RAM bandwidth (~50–60 GB/s) allows loading 7B–12B GGUF models, but generation is slow.",
    bottleneckNote: "Dual-channel DDR4/DDR5 memory bandwidth is 6x–15x slower than GPU VRAM, making prompt evaluation and long reasoning chains noticeably slow.",
    tuningTip: "Set physical CPU core count explicitly in llama.cpp (-t) rather than hyperthreads, and stick to Q4_K_M models under 9B for usable speed.",
    neighbors: ["macbook-air-8gb", "rtx-4060-8gb", "rtx-3060-12gb"],
  },
  {
    slug: "rtx-3080-10gb",
    name: "RTX 3080 10GB",
    shortName: "RTX 3080 10GB",
    vramGB: 10,
    usableGB: 9.4,
    bandwidthGBs: 760,
    os: "cuda",
    amazonQuery: "RTX+3080+10GB+GPU",
    archNote: "760 GB/s GDDR6X makes it fast on anything that fits, but the 10GB VRAM ceiling is awkward for 12B–14B models.",
    bottleneckNote: "Token speed on 7B–9B models beats an RTX 4070, yet 9.4 GB usable VRAM means 12B–14B Q4 models need a short context or partial offload.",
    tuningTip: "Run 7B–9B models at Q5_K_M for quality, and drop 12B–14B models to 4K context with Q8_0 KV Cache to keep them on the GPU.",
    neighbors: ["rtx-3060-12gb", "rtx-4070-12gb", "rtx-5070-12gb"],
  },
  {
    slug: "rtx-5060-ti-16gb",
    name: "RTX 5060 Ti 16GB",
    shortName: "RTX 5060 Ti 16GB",
    vramGB: 16,
    usableGB: 15.2,
    bandwidthGBs: 448,
    os: "cuda",
    amazonQuery: "RTX+5060+Ti+16GB+GPU",
    archNote: "16GB of GDDR7 on a 128-bit bus: the cheapest new card that fits 20B-class models fully on the GPU.",
    bottleneckNote: "448 GB/s is ~55% more bandwidth than the RTX 4060 Ti 16GB, so the same 12B–20B models generate noticeably faster at the same capacity.",
    tuningTip: "Use Q4_K_M for 20B–26B MoE models and Q5_K_M/Q6_K for 9B–14B dense models to use the full 15 GB without spilling.",
    neighbors: ["rtx-4060-ti-16gb", "rtx-5070-12gb", "rtx-5070-ti-16gb"],
  },
  {
    slug: "rtx-5070-12gb",
    name: "RTX 5070 12GB",
    shortName: "RTX 5070 12GB",
    vramGB: 12,
    usableGB: 11.3,
    bandwidthGBs: 672,
    os: "cuda",
    amazonQuery: "RTX+5070+12GB+GPU",
    archNote: "672 GB/s GDDR7 on a 192-bit bus: very fast per token, but capped at 12GB like the RTX 3060 and 4070.",
    bottleneckNote: "Speed is excellent on 7B–14B models; capacity, not compute, blocks 20B+ models from running fully on the GPU.",
    tuningTip: "Pair Q4_K_M weights with Flash Attention; for 20B MoE models, offload a few expert layers to system RAM instead of dropping to Q3.",
    neighbors: ["rtx-4070-12gb", "rtx-5060-ti-16gb", "rtx-5070-ti-16gb"],
  },
  {
    slug: "rtx-5070-ti-16gb",
    name: "RTX 5070 Ti 16GB",
    shortName: "RTX 5070 Ti 16GB",
    vramGB: 16,
    usableGB: 15.2,
    bandwidthGBs: 896,
    os: "cuda",
    amazonQuery: "RTX+5070+Ti+16GB+GPU",
    archNote: "896 GB/s GDDR7 on a 256-bit bus gives 16GB cards near-RTX 3090 token speed.",
    bottleneckNote: "Bandwidth rivals a 3090, but 15.2 GB usable VRAM still stops 27B–32B dense models at Q4 from fitting with a useful context.",
    tuningTip: "For 26B–27B models use IQ4_XS or Q3_K_M with 8K context; for 20B MoE models keep Q4_K_M and enable Q8_0 KV Cache.",
    neighbors: ["rtx-5060-ti-16gb", "rtx-3090-24gb", "rtx-5090-32gb"],
  },
  {
    slug: "rtx-5090-32gb",
    name: "RTX 5090 32GB",
    shortName: "RTX 5090 32GB",
    vramGB: 32,
    usableGB: 30.8,
    bandwidthGBs: 1792,
    os: "cuda",
    amazonQuery: "RTX+5090+32GB+GPU",
    archNote: "32GB of GDDR7 at 1,792 GB/s: the only consumer card that fits 27B–35B models at Q4 with long context.",
    bottleneckNote: "Everything up to ~35B runs fully on the GPU at very high speed; 70B models still need ~45 GB at Q4 and must offload or drop to ~2-bit.",
    tuningTip: "Run 27B–35B models at Q5_K_M/Q6_K for higher quality, and use 32K+ context with Q8_0 KV Cache.",
    neighbors: ["rtx-4090-24gb", "rtx-3090-24gb", "rtx-5070-ti-16gb"],
  },
  {
    slug: "dual-rtx-3090-48gb",
    name: "2x RTX 3090 (48GB total)",
    shortName: "2x RTX 3090 48GB",
    vramGB: 48,
    usableGB: 45.5,
    bandwidthGBs: 936,
    os: "cuda",
    amazonQuery: "RTX+3090+24GB+GPU",
    archNote: "Two used RTX 3090s give 48GB of VRAM for the price of one new high-end card, the classic budget rig for 70B models.",
    bottleneckNote: "Layers are split across both cards, so speed tracks a single 3090's 936 GB/s; 70B Q4 fits with 8K–16K context, 100B+ models still need offload.",
    tuningTip: "In llama.cpp use --split-mode layer (default) and -ngl 99; in Ollama both GPUs are used automatically. A 1000W+ PSU is recommended.",
    neighbors: ["rtx-3090-24gb", "rtx-5090-32gb", "mac-studio-64gb"],
  },
  {
    slug: "mac-studio-64gb",
    name: "Mac Studio 64GB (M4 Max)",
    shortName: "Mac Studio 64GB",
    vramGB: 64,
    usableGB: 50,
    bandwidthGBs: 546,
    os: "mac",
    amazonQuery: "Mac+Studio+M4+Max+64GB",
    archNote: "64GB of unified memory at 546 GB/s holds 70B models at Q4 or 100B-class MoE models at 3-bit, in a silent desktop.",
    bottleneckNote: "macOS lets the GPU use about 75% of memory by default (~48 GB); dense 70B runs at reading speed, while MoE models with few active parameters run fast.",
    tuningTip: "Raise the GPU memory limit with: sudo sysctl iogpu.wired_limit_mb=56000 and use MLX builds for the best speed.",
    neighbors: ["macbook-pro-24gb", "mac-studio-128gb", "dual-rtx-3090-48gb"],
  },
  {
    slug: "mac-studio-128gb",
    name: "Mac Studio / MacBook Pro 128GB (M4 Max)",
    shortName: "Mac 128GB (M4 Max)",
    vramGB: 128,
    usableGB: 100,
    bandwidthGBs: 546,
    os: "mac",
    amazonQuery: "Mac+Studio+M4+Max+128GB",
    archNote: "128GB of unified memory runs gpt-oss-120b, Llama 4 Scout, GLM-4.5-Air and other 100B-class MoE models fully in memory.",
    bottleneckNote: "Capacity is the strength; 546 GB/s bandwidth means dense 70B+ models run at ~5–8 tok/s, while MoE models stay fast.",
    tuningTip: "Raise the GPU memory limit with: sudo sysctl iogpu.wired_limit_mb=112000 to fit larger quants and longer context.",
    neighbors: ["mac-studio-64gb", "mac-studio-512gb", "dgx-spark-128gb"],
  },
  {
    slug: "dgx-spark-128gb",
    name: "NVIDIA DGX Spark 128GB (GB10)",
    shortName: "DGX Spark 128GB",
    vramGB: 128,
    usableGB: 115,
    bandwidthGBs: 273,
    os: "cuda",
    amazonQuery: "NVIDIA+DGX+Spark",
    archNote: "A desktop CUDA box with 128GB of unified LPDDR5X memory: it loads 100B+ models that no gaming GPU can hold.",
    bottleneckNote: "273 GB/s bandwidth is the limit: big MoE models with few active parameters run well, dense 70B models are slow (~3–5 tok/s).",
    tuningTip: "Prefer MoE models (gpt-oss-120b, Qwen3 30B-A3B, GLM-4.5-Air) and NVFP4/MXFP4 builds to get the most speed out of the bandwidth.",
    neighbors: ["mac-studio-128gb", "dual-rtx-3090-48gb", "rtx-5090-32gb"],
  },
  {
    slug: "mac-studio-512gb",
    name: "Mac Studio 512GB (M3 Ultra)",
    shortName: "Mac Studio 512GB",
    vramGB: 512,
    usableGB: 460,
    bandwidthGBs: 819,
    os: "mac",
    amazonQuery: "Mac+Studio+M3+Ultra",
    archNote: "The only single desktop that holds DeepSeek R1/V3 671B at 4-bit, with 819 GB/s of unified memory bandwidth.",
    bottleneckNote: "Frontier MoE models run at usable speed (~15–20 tok/s for 671B with 37B active), but prompt processing on long inputs is slow.",
    tuningTip: "Raise the GPU memory limit with: sudo sysctl iogpu.wired_limit_mb=480000 and use MLX 4-bit builds of the large MoE models.",
    neighbors: ["mac-studio-128gb", "dgx-spark-128gb", "dual-rtx-3090-48gb"],
  },
];

export const MODEL_LIST: ModelSpec[] = [
  // --- NEW 2026 BREAKOUT MODELS ---
  {
    slug: "qwen-3-5-9b",
    name: "Qwen 3.5 9B (Multimodal + Thinking)",
    shortName: "Qwen 3.5 9B",
    paramsB: 8.95,
    kvPer1kGB: 0.065,
    type: "llm",
    cudaOnly: false,
    ollamaCmd: "ollama run qwen3.5:9b",
    mlxCmd: "mlx_lm.generate --model mlx-community/Qwen3.5-9B-4bit --prompt 'Explain KV cache'",
    family: "Qwen 3.5",
    useCase: "2026's best all-round 8GB VRAM model: native vision, tool calling, and thinking mode",
    quantNote: "At Q4_K_M (~5.3–5.6 GB weights + ~0.5 GB 8K KV Cache), Qwen 3.5 9B fits comfortably inside 8GB NVIDIA GPUs and 16GB Macs.",
  },
  {
    slug: "gemma-4-12b",
    name: "Gemma 4 12B (Unified Multimodal)",
    shortName: "Gemma 4 12B",
    paramsB: 12.0,
    kvPer1kGB: 0.075,
    type: "llm",
    cudaOnly: false,
    ollamaCmd: "ollama run gemma4:12b",
    mlxCmd: "ollama run gemma4:12b-mlx",
    family: "Gemma 4",
    useCase: "Encoder-free text + vision + audio model with 256K context and strong local coding (72% LiveCodeBench)",
    quantNote: "Needs ~7.7–8.5 GB total at Q4_K_M (8K context): runs natively on 12GB GPUs and 16GB Macs, but spills over on 8GB cards without partial offload.",
  },
  {
    slug: "qwen-3-6-35b-a3b",
    name: "Qwen 3.6 35B-A3B (MoE · 3B Active)",
    shortName: "Qwen 3.6 35B-A3B",
    paramsB: 35.0,
    activeParamsB: 3.0,
    kvPer1kGB: 0.095,
    type: "llm",
    cudaOnly: false,
    ollamaCmd: "ollama run qwen3.6:35b-a3b",
    mlxCmd: "mlx_lm.generate --model mlx-community/Qwen3.6-35B-A3B-4bit --prompt 'Write a FastAPI route'",
    family: "Qwen 3.6",
    useCase: "Blazing-fast Mixture-of-Experts coding & reasoning (35B knowledge at 3B token speed)",
    quantNote: "Mixture-of-Experts loads all 35B weights (~21–22 GB at Q4_K_M, needing a 24GB GPU or 24GB–32GB Mac), but only activates 3B parameters per token—delivering 4x–6x higher tok/s than dense 32B models.",
  },
  // --- EXISTING CORE MODELS ---
  { slug: "deepseek-r1-7b", name: "DeepSeek-R1 Distill Qwen 7B", shortName: "DeepSeek-R1 7B", paramsB: 7.6, kvPer1kGB: 0.055, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:7b", mlxCmd: "mlx_lm.generate --model mlx-community/DeepSeek-R1-Distill-Qwen-7B-4bit --prompt 'Solve x^2=16'", family: "DeepSeek-R1", useCase: "Fast local chain-of-thought reasoning and math", quantNote: "Q4_K_M retains strong math/logic accuracy while fitting inside ~5.7 GB total memory." },
  { slug: "deepseek-r1-8b", name: "DeepSeek-R1 Distill Llama 8B", shortName: "DeepSeek-R1 8B", paramsB: 8.0, kvPer1kGB: 0.125, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:8b", mlxCmd: "mlx_lm.generate --model mlx-community/DeepSeek-R1-Distill-Llama-8B-4bit --prompt 'Hello'", family: "DeepSeek-R1", useCase: "General reasoning & coding distilled onto Llama 3.1 8B", quantNote: "Uses ~2x more KV Cache per 1K tokens than the Qwen 7B distill—watch context size on 8GB GPUs." },
  { slug: "deepseek-r1-14b", name: "DeepSeek-R1 Distill Qwen 14B", shortName: "DeepSeek-R1 14B", paramsB: 14.8, kvPer1kGB: 0.085, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:14b", mlxCmd: "mlx_lm.generate --model mlx-community/DeepSeek-R1-Distill-Qwen-14B-4bit --prompt 'Hello'", family: "DeepSeek-R1", useCase: "Best quality-to-VRAM sweet spot for local coding and multi-step reasoning", quantNote: "Requires ~10.2 GB at Q4_K_M (8K context)—ideal for 12GB GPUs and 16GB Macs, but too large for 8GB cards." },
  { slug: "deepseek-r1-32b", name: "DeepSeek-R1 Distill Qwen 32B", shortName: "DeepSeek-R1 32B", paramsB: 32.8, kvPer1kGB: 0.125, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:32b", mlxCmd: "mlx_lm.generate --model mlx-community/DeepSeek-R1-Distill-Qwen-32B-4bit --prompt 'Hello'", family: "DeepSeek-R1", useCase: "Near-frontier local reasoning and complex code refactoring", quantNote: "Needs ~21.2 GB at Q4_K_M (8K context), making 24GB VRAM GPUs or 24GB–32GB Macs the realistic entry point." },
  { slug: "deepseek-r1-70b", name: "DeepSeek-R1 Distill Llama 70B", shortName: "DeepSeek-R1 70B", paramsB: 70.6, kvPer1kGB: 0.31, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:70b", family: "DeepSeek-R1", useCase: "Heavyweight enterprise-grade offline reasoning", quantNote: "Exceeds every single 24GB consumer GPU (~45 GB at Q4_K_M); requires dual 24GB GPUs, 64GB+ Mac, or cloud A100/H100." },
  { slug: "qwen-2-5-7b", name: "Qwen 2.5 / Coder 7B", shortName: "Qwen 2.5 7B", paramsB: 7.6, kvPer1kGB: 0.055, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen2.5-coder:7b", mlxCmd: "mlx_lm.generate --model mlx-community/Qwen2.5-Coder-7B-Instruct-4bit --prompt 'Hello'", family: "Qwen 2.5", useCase: "Fast IDE autocomplete, Python/JS debugging, and local chat", quantNote: "Lean GQA architecture keeps KV Cache tiny (~0.44 GB at 8K), making it a proven pick for 8GB GPUs and 8GB Macs." },
  { slug: "qwen-2-5-14b", name: "Qwen 2.5 / Coder 14B", shortName: "Qwen 2.5 14B", paramsB: 14.8, kvPer1kGB: 0.085, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen2.5-coder:14b", mlxCmd: "mlx_lm.generate --model mlx-community/Qwen2.5-Coder-14B-Instruct-4bit --prompt 'Hello'", family: "Qwen 2.5", useCase: "Full-file code generation, SQL, and technical writing", quantNote: "Fits comfortably on 12GB VRAM GPUs at Q4_K_M (~10.2 GB total) and shines at Q5_K_M on 16GB cards." },
  { slug: "qwen-2-5-32b", name: "Qwen 2.5 / QwQ 32B", shortName: "Qwen 2.5 32B", paramsB: 32.8, kvPer1kGB: 0.125, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwq:32b", mlxCmd: "mlx_lm.generate --model mlx-community/QwQ-32B-4bit --prompt 'Hello'", family: "Qwen 2.5", useCase: "Production-grade local coding assistant rivaling cloud APIs", quantNote: "Requires ~21.2 GB at Q4_K_M; fits natively on RTX 3090/4090 24GB with room for 8K–16K context." },
  { slug: "llama-3-1-8b", name: "Llama 3.1 8B Instruct", shortName: "Llama 3.1 8B", paramsB: 8.0, kvPer1kGB: 0.125, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama3.1:8b", mlxCmd: "mlx_lm.generate --model mlx-community/Meta-Llama-3.1-8B-Instruct-4bit --prompt 'Hello'", family: "Llama", useCase: "General-purpose offline chat, summarization, and tool calling", quantNote: "Very reliable at Q4_K_M (~6.5 GB at 8K context), fitting cleanly inside 8GB VRAM GPUs." },
  { slug: "llama-3-3-70b", name: "Llama 3.3 70B Instruct", shortName: "Llama 3.3 70B", paramsB: 70.6, kvPer1kGB: 0.31, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama3.3:70b", family: "Llama", useCase: "High-accuracy general assistant and long-form synthesis", quantNote: "Needs ~45 GB at Q4_K_M; impractical on single consumer GPUs without cloud rental or 64GB+ unified memory." },
  { slug: "flux-1-schnell", name: "FLUX.1 Schnell (12B Image)", shortName: "FLUX.1 Schnell", paramsB: 12.0, kvPer1kGB: 0, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI / Draw Things -> flux1-schnell-fp8.safetensors", family: "FLUX.1", useCase: "4-step photorealistic local image generation with accurate text rendering", quantNote: "Includes ~2.8 GB for T5-XXL/CLIP text encoders alongside the 12B transformer; a Q4 GGUF (or NF4) build brings total footprint to ~10.7 GB." },
  { slug: "flux-1-dev", name: "FLUX.1 Dev (12B Image)", shortName: "FLUX.1 Dev", paramsB: 12.0, kvPer1kGB: 0, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> flux1-dev-Q4_K_S.gguf + t5xxl_fp8", family: "FLUX.1", useCase: "High-detail 20–28 step image synthesis and LoRA workflows", quantNote: "Needs ~10.7 GB in Q4 GGUF or ~16.3 GB in FP8; on 8GB GPUs, offload T5-XXL to CPU RAM in ComfyUI." },
  { slug: "wan-2-2-1-3b", name: "Wan 2.2 1.3B Video", shortName: "Wan 2.2 1.3B", paramsB: 1.3, kvPer1kGB: 0, type: "vid", cudaOnly: true, ollamaCmd: "python generate.py --task t2v-1.3B --offload_model True", family: "Wan 2.2", useCase: "Fast 480p local text-to-video on consumer NVIDIA GPUs", quantNote: "Even though the diffusion backbone is 1.3B, T5 text encoding + video VAE activations push total VRAM to ~6.4 GB with offloading." },
  { slug: "wan-2-2-14b", name: "Wan 2.2 14B Cinema Video", shortName: "Wan 2.2 14B", paramsB: 14.0, kvPer1kGB: 0, type: "vid", cudaOnly: true, ollamaCmd: "python generate.py --task t2v-14B --offload_model True --t5_cpu", family: "Wan 2.2", useCase: "High-fidelity 480p/720p local video generation", quantNote: "Heavy temporal activations require ~11.5 GB in Q4/GGUF with aggressive --offload_model True --t5_cpu flags, or 24GB+ for smooth native runs." },
  // --- DEC 2026 EXPANSION ---
  { slug: "gpt-oss-20b", name: "GPT-OSS-20B (OpenAI Open-Weight MoE)", shortName: "GPT-OSS-20B", paramsB: 21.0, activeParamsB: 3.6, kvPer1kGB: 0.05, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gpt-oss:20b", family: "GPT-OSS", useCase: "OpenAI's open-weight reasoning model with tool use, built for 16GB machines", quantNote: "Ships natively in 4-bit MXFP4 (~13 GB of weights), so a 16GB GPU or a 16GB–24GB Mac is the realistic floor; only ~3.6B parameters are active per token." },
  { slug: "gemma-4-26b-a4b", name: "Gemma 4 26B-A4B (MoE · 4B Active)", shortName: "Gemma 4 26B-A4B", paramsB: 26.0, activeParamsB: 4.0, kvPer1kGB: 0.08, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:26b", family: "Gemma 4", useCase: "Fast Mixture-of-Experts chat, vision and coding with 26B-class knowledge", quantNote: "All 26B weights must sit in memory (~15–16 GB at Q4), but only ~4B are active per token, so it generates far faster than a dense 26B model." },
  { slug: "gemma-4-31b", name: "Gemma 4 31B (Dense Multimodal)", shortName: "Gemma 4 31B", paramsB: 31.0, kvPer1kGB: 0.12, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:31b", family: "Gemma 4", useCase: "Google's strongest open Gemma 4 model for local reasoning and long documents", quantNote: "Needs ~19–20 GB at Q4_K_M (8K context): a 24GB GPU or 32GB Mac is the entry point, and 16GB cards must offload heavily." },
  { slug: "qwen-3-6-27b", name: "Qwen 3.6 27B (Dense)", shortName: "Qwen 3.6 27B", paramsB: 27.0, kvPer1kGB: 0.1, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3.6:27b", family: "Qwen 3.6", useCase: "Dense 27B coding and agent model", quantNote: "Around 17–18 GB total at Q4_K_M with 8K context, so it fits 24GB cards with room for 16K+ context but not 16GB cards." },
  { slug: "qwen-4-35b-a3b", name: "Qwen4 35B-A3B (MoE · 3B Active + 20B N-gram Embeddings)", shortName: "Qwen4 35B-A3B", paramsB: 57.0, activeParamsB: 3.0, kvPer1kGB: 0.025, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen4:35b-a3b", mlxCmd: "ollama run qwen4:35b-a3b-nvfp4", family: "Qwen4", useCase: "Alibaba's first open-weight Qwen4 model: fast MoE coding, agents and image input with a native 1M-token context", quantNote: "Despite the 35B-A3B name, the checkpoint stores ~57B parameters (35B MoE + 20B n-gram embeddings + 2B MTP head), so the 4-bit Ollama build is ~36–37 GB: a 48GB GPU or 64GB Mac is the realistic floor, and 24GB–32GB cards must offload. Only ~3B parameters are active per token, and 30 of its 40 layers use linear attention, so the KV cache stays small even at long context." },
  // --- STEP 3 HIGH-INTENT MODELS ---
  { slug: "phi-4-14b", name: "Microsoft Phi-4 14B", shortName: "Phi-4 14B", paramsB: 14.7, kvPer1kGB: 0.16, type: "llm", cudaOnly: false, ollamaCmd: "ollama run phi4:14b", mlxCmd: "mlx_lm.generate --model mlx-community/phi-4-4bit --prompt 'Hello'", family: "Phi-4", useCase: "Compact STEM, math, and structured reasoning", quantNote: "Needs ~9.9 GB at Q4_K_M with 8K context, making it one of the sharpest 14B models for RTX 3060 12GB and RTX 4070 cards." },
  { slug: "qwen-2-5-coder-32b", name: "Qwen 2.5 Coder 32B Instruct", shortName: "Qwen 2.5 Coder 32B", paramsB: 32.8, kvPer1kGB: 0.125, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen2.5-coder:32b", mlxCmd: "mlx_lm.generate --model mlx-community/Qwen2.5-Coder-32B-Instruct-4bit --prompt 'Hello'", family: "Qwen 2.5", useCase: "Dedicated local code generation, refactoring, and IDE autocomplete", quantNote: "Uses ~21.2 GB at Q4_K_M (8K context); fits 100% inside a 24GB RTX 3090/4090 or 32GB+ Apple Silicon Mac." },
  { slug: "mistral-small-3-1-24b", name: "Mistral Small 3.1 24B (Vision)", shortName: "Mistral Small 3.1 24B", paramsB: 24.0, kvPer1kGB: 0.11, type: "llm", cudaOnly: false, ollamaCmd: "ollama run mistral-small3.1:24b", mlxCmd: "mlx_lm.generate --model mlx-community/Mistral-Small-3.1-24B-Instruct-2503-4bit --prompt 'Hello'", family: "Mistral", useCase: "Fast 24B multimodal assistant with strong function calling and vision", quantNote: "Requires ~15.8 GB at Q4_K_M; sits right on the edge of 16GB GPUs (use 4K–8K context + Q8_0 KV Cache) and runs effortlessly on 24GB cards." },
  { slug: "gemma-3-27b", name: "Gemma 3 27B Instruct (Multimodal)", shortName: "Gemma 3 27B", paramsB: 27.4, kvPer1kGB: 0.12, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma3:27b", mlxCmd: "mlx_lm.generate --model mlx-community/gemma-3-27b-it-4bit --prompt 'Hello'", family: "Gemma 3", useCase: "High-quality single-GPU writing, vision understanding, and 128K context", quantNote: "Takes ~17.8 GB at Q4_K_M with 8K context; a 24GB GPU or 32GB Mac is recommended for smooth native speed." },
  { slug: "sd-3-5-large", name: "Stable Diffusion 3.5 Large (8B Image)", shortName: "SD 3.5 Large", paramsB: 8.1, kvPer1kGB: 0, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> sd3.5_large_fp8_scaled.safetensors", family: "Stable Diffusion", useCase: "High-resolution local text-to-image with strong prompt adherence and typography", quantNote: "With T5-XXL + dual CLIP text encoders, FP8 runs around ~11–12 GB VRAM; offload T5 to CPU RAM on 8GB cards." },
  { slug: "hunyuan-video-13b", name: "HunyuanVideo 13B (Cinema Video)", shortName: "HunyuanVideo 13B", paramsB: 13.0, kvPer1kGB: 0, type: "vid", cudaOnly: true, ollamaCmd: "ComfyUI -> hunyuan_video_t2v_720p_bf16 / fp8 + block swap", family: "HunyuanVideo", useCase: "Open-source 720p cinematic text-to-video generation on NVIDIA GPUs", quantNote: "Heavy temporal attention requires ~14–16 GB in FP8/GGUF with ComfyUI block swapping, or 24GB VRAM for clean 720p runs." },
  { slug: "ltx-video", name: "LTX-Video 2B (Fast Local Video)", shortName: "LTX-Video 2B", paramsB: 2.0, kvPer1kGB: 0, type: "vid", cudaOnly: true, ollamaCmd: "ComfyUI -> ltx-video-2b-v0.9.5.safetensors", family: "LTX-Video", useCase: "Near real-time local text-to-video and image-to-video", quantNote: "Compact 2B DiT backbone fits in ~6.5–8 GB VRAM when paired with FP8 T5 text-encoder offloading." },
  { slug: "cogvideox-5b", name: "CogVideoX-5B (Text & Image-to-Video)", shortName: "CogVideoX-5B", paramsB: 5.0, kvPer1kGB: 0, type: "vid", cudaOnly: true, ollamaCmd: "ComfyUI / Diffusers -> THUDM/CogVideoX-5b (INT8 / CPU offload)", family: "CogVideoX", useCase: "Coherent 6-second 480p video clips", quantNote: "Needs ~10–12 GB VRAM with sequential CPU offloading and VAE slicing, or 16GB–24GB for faster generation." },
  // --- RADAR 2026 BATCH 1 (11 VERIFIED HF GGUF MODELS) ---
  { slug: "qwen-3-5-4b", name: "Qwen 3.5 4B Instruct", shortName: "Qwen 3.5 4B", paramsB: 4.2, kvPer1kGB: 0.045, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3.5:4b", mlxCmd: "mlx_lm.generate --model mlx-community/Qwen3.5-4B-4bit --prompt 'Hello'", family: "Qwen 3.5", useCase: "Ultra-lightweight local chat, extraction, and coding", quantNote: "Verified Q4_K_M GGUF weights take 2.55 GiB (IQ4_XS 2.31 GiB, Q8_0 4.17 GiB) with 256K native context, fitting comfortably inside 4GB–6GB VRAM GPUs and 8GB unified memory Macs." },
  { slug: "gemma-4-e2b", name: "Gemma 4 E2B (Edge Multimodal)", shortName: "Gemma 4 E2B", paramsB: 4.6, activeParamsB: 2.3, kvPer1kGB: 0.04, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:e2b", family: "Gemma 4", useCase: "Fast on-device multimodal assistant for laptops", quantNote: "Stores 4.6B total parameters with ~2.3B effective active weights; 3-bit/4-bit GGUF builds sit around 2.1–2.7 GiB, leaving room for 8K–16K context on 4GB–6GB cards." },
  { slug: "gemma-4-e4b", name: "Gemma 4 E4B (Edge Multimodal)", shortName: "Gemma 4 E4B", paramsB: 7.5, activeParamsB: 4.5, kvPer1kGB: 0.06, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:e4b", family: "Gemma 4", useCase: "Compact local reasoning, vision, and audio-capable assistant", quantNote: "7.5B total parameters (~4.5B effective); Q4_0 GGUF weighs 3.93 GiB, running cleanly on 6GB–8GB VRAM GPUs and 8GB–16GB Macs without CPU offload." },
  { slug: "qwen-3-vl-8b", name: "Qwen3-VL 8B Instruct (Vision)", shortName: "Qwen3-VL 8B", paramsB: 8.2, kvPer1kGB: 0.075, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3-vl:8b", family: "Qwen 3", useCase: "Local OCR, screenshot analysis, and document vision", quantNote: "Verified Q4_K_M GGUF weights are 4.68 GiB (Q8_0 8.11 GiB) plus ~0.8 GiB for the mmproj vision encoder; fits 8GB GPUs at 4K–8K context and 12GB GPUs with full headroom." },
  { slug: "ornith-1-5-9b", name: "Ornith 1.5 9B", shortName: "Ornith 1.5 9B", paramsB: 9.2, kvPer1kGB: 0.065, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ornith-ai/Ornith-1.5-9B-GGUF:Q4_K_M", family: "Ornith 1.5", useCase: "High-throughput 9B general assistant and coding model", quantNote: "Verified Q4_K_M GGUF takes 5.38 GiB (Q5_K_M 6.19 GiB, Q8_0 9.11 GiB) with 256K native context; runs smoothly on RTX 4060 8GB at 8K context or RTX 3060 12GB at Q5_K_M." },
  { slug: "qwen-image-2-1-turbo", name: "Qwen-Image 2.1 Turbo (7B Image)", shortName: "Qwen-Image 2.1 Turbo", paramsB: 7.1, kvPer1kGB: 0, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> Qwen-Image-2.1-Turbo-Q4_K_M.gguf", family: "Qwen Image", useCase: "Fast few-step local text-to-image with crisp typography", quantNote: "Verified 7.1B DiT backbone is 3.91 GiB in Q4_K_M (7.12 GiB in Q8_0); with text encoder and VAE loaded, 12GB GPUs run natively while 8GB cards need CPU text-encoder offload." },
  { slug: "inkling-2-mini", name: "Inkling 2 Mini 26B", shortName: "Inkling 2 Mini", paramsB: 26.1, kvPer1kGB: 0.09, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Inkling-2-Mini-GGUF:UD-Q4_K_M", family: "Inkling 2", useCase: "Long-context (1M native) local writing, analysis, and agent tasks", quantNote: "Verified UD-Q4_K_M is 15.47 GiB (UD-IQ4_XS 14.65 GiB, UD-Q3_K_XL 12.70 GiB); 16GB cards require Q3_K_XL or partial offload, while 24GB GPUs run Q4_K_M natively." },
  { slug: "qwen-3-8-27b", name: "Qwen 3.8 27B (Dense)", shortName: "Qwen 3.8 27B", paramsB: 27.3, kvPer1kGB: 0.1, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Qwen3.8-27B-GGUF:UD-Q4_K_M", family: "Qwen 3.8", useCase: "Flagship single-GPU 27B coding, reasoning, and 256K-context workflows", quantNote: "Verified UD-Q4_K_M weighs 15.43 GiB (UD-IQ4_XS 13.37 GiB, Q8_0 27.05 GiB); fits cleanly on RTX 3090/4090 24GB and 32GB Macs, while 16GB GPUs must drop to IQ4_XS/Q3_K_XL." },
  { slug: "artemis-31b", name: "Artemis 31B v1.2", shortName: "Artemis 31B", paramsB: 30.7, kvPer1kGB: 0.11, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf bartowski/TheDrummer_Artemis-31B-v1.2-GGUF:Q4_K_M", family: "Artemis", useCase: "Creative long-form writing and roleplay", quantNote: "Verified Q4_K_M GGUF is 18.18 GiB (IQ4_XS 16.05 GiB, Q5_K_M 21.89 GiB); built for 24GB GPUs or 32GB Macs at 8K–16K context with Q8_0 KV cache." },
  { slug: "ornith-1-5-35b-a3b", name: "Ornith 1.5 35B-A3B (MoE · 3B Active)", shortName: "Ornith 1.5 35B-A3B", paramsB: 35.5, activeParamsB: 3.0, kvPer1kGB: 0.05, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ornith-ai/Ornith-1.5-35B-A3B-GGUF:Q4_K_M", family: "Ornith 1.5", useCase: "High-speed sparse MoE coding and chat with 35B knowledge", quantNote: "Verified Q4_K_M is 20.22 GiB (Q5_K_M 23.61 GiB) with only ~3B active parameters per token—fits 24GB GPUs at 8K context and generates at small-model speed." },
  { slug: "qwen-3-8-flash-next", name: "Qwen 3.8 Flash Next (177B MoE)", shortName: "Qwen 3.8 Flash Next", paramsB: 176.9, activeParamsB: 12.0, kvPer1kGB: 0.08, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF:IQ2_XS", family: "Qwen 3.8", useCase: "Frontier-scale 177B open-weight MoE for multi-GPU rigs, 128GB Macs, or Cloud GPUs", quantNote: "Full 176.9B checkpoint needs ~104 GB at standard Q4 or 61.9–70.6 GiB in 2-bit/3-bit GSQ quants; impossible on single consumer cards—use dual/quad 24GB–32GB GPUs or rent Cloud A100/H100." },
  { slug: "nanbeige-4-3-3b", name: "Nanbeige4.3 3B (Looped Agent Model)", shortName: "Nanbeige4.3 3B", paramsB: 4.17, kvPer1kGB: 0.06, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf Nanbeige/Nanbeige4.3-3B-GGUF:Q4_K_M --jinja -ngl 99 -fa on", family: "Nanbeige 4.3", useCase: "Small Apache-2.0 agent model for coding, tool use, and deep research with a 512K native context", quantNote: "3B non-embedding parameters (~4.2B stored with embeddings) in a looped Transformer; the official GGUF lists Q4_K_M at 2.60 GiB, Q6_K at 3.47 GiB and Q8_0 at 4.13 GiB, so even 8GB cards and 8GB Macs keep it fully in memory. The KV figure here is an estimate—very long contexts (64K+) grow memory quickly." },
  { slug: "ideogram-4-6-dev", name: "Ideogram 4.6 Dev (9.3B Image + Editing)", shortName: "Ideogram 4.6 Dev", paramsB: 9.3, kvPer1kGB: 0, encoderGB: 9.4, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI 0.48+ -> Ideogram 4.6 template + Q4_K_M GGUF (or ideogram_4.6_int8_convrot.safetensors)", family: "Ideogram", useCase: "One-sentence image editing and text-to-image with strong typography in 12 steps", quantNote: "Community Q4_K_M GGUF builds of the 9.3B transformer are ~5.8 GB, but the Qwen3-VL-8B text encoder is another ~9.4 GB in int8. The totals here count both loaded together, which calls for a 24GB GPU; smaller cards have to offload the encoder to system RAM. Weights are gated and free for non-commercial use, or for commercial use under US$1M annual revenue." },
  { slug: "mistral-5-nano", name: "Mistral 5 Nano Preview 95B-A7B (NemoChonk MoE · 7B Active)", shortName: "Mistral 5 Nano", paramsB: 95.2, activeParamsB: 6.7, kvPer1kGB: 0.005, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF:UD-Q4_K_XL", family: "Mistral", useCase: "Mistral's open-weight multimodal MoE for coding and agents with a 1M-token context, aimed at 64GB+ memory machines", quantNote: "All 95.2B parameters must sit in memory even though only ~6.7B are active per token: the UD-Q4_K_XL GGUF is ~53 GB, so 64GB of combined VRAM and RAM is a tight minimum and 96GB+ is comfortable. No single consumer GPU holds it at 4-bit; 16GB-32GB cards need expert layers offloaded to system RAM, or a 2-bit build (~29 GB) at lower quality. Needs a recent llama.cpp build with Mistral 5 support (added December 2026)." },
  { slug: "muse-glimmer-1-5-30b", name: "Meta Muse Glimmer 1.5 30B (Dense Multimodal)", shortName: "Muse Glimmer 1.5 30B", paramsB: 29.6, kvPer1kGB: 0.02, type: "llm", cudaOnly: false, ollamaCmd: "ollama run muse-glimmer-1.5:30b", mlxCmd: "mlx_vlm.generate --model mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit --max-tokens 4000 --prompt 'Write a FastAPI route'", family: "Muse Glimmer", useCase: "Meta's Apache-2.0 open model for local coding and agents, with image input and a 1M-token context", quantNote: "The 29.6B total includes a ~1.8B vision encoder. The default Ollama build is a 19 GB download, while text-only 4-bit GGUF files run about 15.7-17.3 GB, so a 24GB GPU or 32GB Mac is the comfortable floor. A 24GB Mac is a tight fit, and 16GB cards need a 3-bit or smaller GGUF (~14 GB or less) or partial offload. Only 13 of its 52 layers keep full-length attention, so the KV cache stays small: the figure here is an estimate based on that layout." },
  // --- EVERGREEN HIGH-SEARCH MODELS (added 2026-12-20) ---
  { slug: "gpt-oss-120b", name: "GPT-OSS-120B (OpenAI Open-Weight MoE)", shortName: "GPT-OSS-120B", paramsB: 117, activeParamsB: 5.1, kvPer1kGB: 0.074, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gpt-oss:120b", family: "GPT-OSS", useCase: "OpenAI's larger open-weight reasoning model with tool use and adjustable reasoning effort", quantNote: "Ships natively in MXFP4 (~63–65 GB of weights), so it needs about 64GB+ of memory: an 80GB GPU, a 96–128GB Mac, a DGX Spark, or a 24–32GB GPU with the expert layers offloaded to system RAM. Only ~5.1B parameters are active per token, so it runs fast once loaded." },
  { slug: "qwen-3-30b-a3b", name: "Qwen3 30B-A3B (MoE · 3B Active)", shortName: "Qwen3 30B-A3B", paramsB: 30.5, activeParamsB: 3.3, kvPer1kGB: 0.098, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3:30b", family: "Qwen 3", useCase: "Fast MoE chat, reasoning and coding with 30B knowledge at small-model speed", quantNote: "All 30.5B weights must sit in memory (~18–19 GB at Q4_K_M), but only ~3.3B are active per token, so a 24GB GPU runs it very fast and 16GB cards can keep most experts on the GPU with partial offload." },
  { slug: "qwen-3-coder-30b-a3b", name: "Qwen3-Coder 30B-A3B Instruct (MoE)", shortName: "Qwen3-Coder 30B-A3B", paramsB: 30.5, activeParamsB: 3.3, kvPer1kGB: 0.098, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3-coder:30b", family: "Qwen 3", useCase: "Local agentic coding model for Cline, Continue, Aider and OpenCode", quantNote: "Same footprint as Qwen3 30B-A3B (~19 GB at Q4_K_M with 8K context). Agentic coding uses long contexts, so budget 2–4 GB more for 32K+ tokens or use Q8_0 KV cache." },
  { slug: "qwen-3-32b", name: "Qwen3 32B (Dense)", shortName: "Qwen3 32B", paramsB: 32.8, kvPer1kGB: 0.262, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3:32b", family: "Qwen 3", useCase: "Strong dense 32B reasoning and coding model with thinking mode", quantNote: "Needs ~22 GB at Q4_K_M with 8K context; it fits a 24GB GPU at short context, but its KV cache is large, so long contexts need Q8_0 KV cache or more memory." },
  { slug: "qwen-3-14b", name: "Qwen3 14B (Dense)", shortName: "Qwen3 14B", paramsB: 14.8, kvPer1kGB: 0.164, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3:14b", family: "Qwen 3", useCase: "Balanced local reasoning and coding model for 12GB–16GB GPUs", quantNote: "About 10–11 GB at Q4_K_M with 8K context: fits a 12GB GPU at short context and a 16GB GPU with room for 16K+." },
  { slug: "qwen-3-8b", name: "Qwen3 8B (Dense)", shortName: "Qwen3 8B", paramsB: 8.2, kvPer1kGB: 0.147, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3:8b", family: "Qwen 3", useCase: "Everyday local chat, tool calling and coding with thinking mode", quantNote: "About 6.8 GB at Q4_K_M with 8K context, so it fits 8GB GPUs; thinking mode produces long outputs, so keep context at 8K on 8GB cards." },
  { slug: "qwen-3-235b-a22b", name: "Qwen3 235B-A22B (MoE · 22B Active)", shortName: "Qwen3 235B-A22B", paramsB: 235, activeParamsB: 22, kvPer1kGB: 0.192, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Qwen3-235B-A22B-Instruct-2507-GGUF:UD-Q4_K_XL", family: "Qwen 3", useCase: "Frontier-class open MoE for multi-GPU rigs and 192GB+ Macs", quantNote: "Needs ~135–140 GB at Q4 and ~80 GB at 2-bit. A 192–256GB Mac or a multi-GPU server is the realistic floor; 24–32GB cards can only run it with most experts in system RAM." },
  { slug: "deepseek-r1-671b", name: "DeepSeek-R1 671B (Full MoE · 37B Active)", shortName: "DeepSeek-R1 671B", paramsB: 671, activeParamsB: 37, kvPer1kGB: 0.07, type: "llm", cudaOnly: false, ollamaCmd: "ollama run deepseek-r1:671b", family: "DeepSeek-R1", useCase: "The full DeepSeek reasoning model, not a distill", quantNote: "Needs ~400 GB at Q4 and ~130–180 GB with Unsloth's 1.58–2-bit dynamic quants. A 512GB Mac Studio is the only single desktop that holds the 4-bit build; most people run the small distills (7B–70B) instead." },
  { slug: "deepseek-v3-671b", name: "DeepSeek-V3 671B (MoE · 37B Active)", shortName: "DeepSeek-V3 671B", paramsB: 671, activeParamsB: 37, kvPer1kGB: 0.07, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/DeepSeek-V3-0324-GGUF:UD-Q2_K_XL", family: "DeepSeek", useCase: "DeepSeek's general chat and coding flagship (non-reasoning)", quantNote: "Same size as R1: ~400 GB at Q4, ~230 GB at 2-bit dynamic quants. Realistic hardware is a 512GB Mac Studio, a multi-GPU server, or a CPU server with 512GB+ RAM." },
  { slug: "llama-3-1-70b", name: "Llama 3.1 70B Instruct", shortName: "Llama 3.1 70B", paramsB: 70.6, kvPer1kGB: 0.31, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama3.1:70b", family: "Llama", useCase: "Popular 70B general assistant and fine-tuning base", quantNote: "~45 GB at Q4_K_M with 8K context: two 24GB GPUs, a 64GB Mac or a DGX Spark. A single 24GB card needs a 2-bit quant (~25 GB) or heavy offload." },
  { slug: "llama-3-1-405b", name: "Llama 3.1 405B Instruct", shortName: "Llama 3.1 405B", paramsB: 405, kvPer1kGB: 0.516, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama3.1:405b", family: "Llama", useCase: "Meta's largest dense open model", quantNote: "~240 GB at Q4: only a 512GB Mac Studio or a multi-GPU server holds it, and dense 405B is slow everywhere (~2–4 tok/s on a Mac)." },
  { slug: "llama-4-scout", name: "Llama 4 Scout 17B-16E (109B MoE)", shortName: "Llama 4 Scout", paramsB: 109, activeParamsB: 17, kvPer1kGB: 0.196, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama4:scout", family: "Llama 4", useCase: "Meta's multimodal MoE with a very long context window", quantNote: "All 109B weights must load (~65 GB at Q4), with 17B active per token: a 96–128GB Mac or DGX Spark runs it, and 24GB GPUs need most experts offloaded to RAM." },
  { slug: "llama-4-maverick", name: "Llama 4 Maverick 17B-128E (400B MoE)", shortName: "Llama 4 Maverick", paramsB: 400, activeParamsB: 17, kvPer1kGB: 0.196, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Llama-4-Maverick-17B-128E-Instruct-GGUF:Q4_K_M", family: "Llama 4", useCase: "Meta's large multimodal MoE", quantNote: "~240 GB at Q4: a 256–512GB Mac Studio or multi-GPU server. With only 17B active it runs faster than its size suggests once loaded." },
  { slug: "llama-3-2-3b", name: "Llama 3.2 3B Instruct", shortName: "Llama 3.2 3B", paramsB: 3.2, kvPer1kGB: 0.115, type: "llm", cudaOnly: false, ollamaCmd: "ollama run llama3.2:3b", family: "Llama", useCase: "Tiny on-device assistant for laptops and old GPUs", quantNote: "About 3 GB at Q4_K_M with 8K context: runs on 4GB GPUs, 8GB Macs and CPU-only PCs." },
  { slug: "mistral-7b", name: "Mistral 7B Instruct", shortName: "Mistral 7B", paramsB: 7.25, kvPer1kGB: 0.131, type: "llm", cudaOnly: false, ollamaCmd: "ollama run mistral:7b", family: "Mistral", useCase: "Classic lightweight local chat model", quantNote: "About 6.1 GB at Q4_K_M with 8K context, so it fits 8GB GPUs and 16GB Macs easily." },
  { slug: "mistral-nemo-12b", name: "Mistral Nemo 12B Instruct", shortName: "Mistral Nemo 12B", paramsB: 12.2, kvPer1kGB: 0.164, type: "llm", cudaOnly: false, ollamaCmd: "ollama run mistral-nemo:12b", family: "Mistral", useCase: "128K-context 12B model popular for writing and roleplay", quantNote: "About 9.3 GB at Q4_K_M with 8K context: a good fit for 12GB GPUs; long contexts grow memory quickly." },
  { slug: "gemma-3-12b", name: "Gemma 3 12B Instruct (Multimodal)", shortName: "Gemma 3 12B", paramsB: 12.2, kvPer1kGB: 0.2, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma3:12b", family: "Gemma 3", useCase: "Mid-size Gemma with image input and 128K context", quantNote: "About 9.6 GB at Q4_K_M with 8K context: fits 12GB GPUs and 16GB Macs." },
  { slug: "gemma-3-4b", name: "Gemma 3 4B Instruct (Multimodal)", shortName: "Gemma 3 4B", paramsB: 4.3, kvPer1kGB: 0.09, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma3:4b", family: "Gemma 3", useCase: "Small multimodal model for laptops and 4–6GB GPUs", quantNote: "About 4.1 GB at Q4_K_M with 8K context, including the vision encoder overhead." },
  { slug: "phi-4-mini", name: "Phi-4 Mini 3.8B Instruct", shortName: "Phi-4 Mini", paramsB: 3.8, kvPer1kGB: 0.131, type: "llm", cudaOnly: false, ollamaCmd: "ollama run phi4-mini", family: "Phi-4", useCase: "Small reasoning and function-calling model", quantNote: "About 4.1 GB at Q4_K_M with 8K context: runs on 4GB+ GPUs and 8GB Macs." },
  { slug: "kimi-k2", name: "Kimi K2 Instruct (1T MoE · 32B Active)", shortName: "Kimi K2", paramsB: 1040, activeParamsB: 32, kvPer1kGB: 0.07, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Kimi-K2-Instruct-GGUF:UD-Q2_K_XL", family: "Kimi", useCase: "Moonshot's 1-trillion-parameter agentic coding model", quantNote: "~600 GB at Q4 and ~380 GB at 2-bit dynamic quants: beyond any single desktop at 4-bit. A 512GB Mac Studio can run the ~1.8-bit build; most people use the API." },
  { slug: "glm-4-5-air", name: "GLM-4.5-Air (106B MoE · 12B Active)", shortName: "GLM-4.5-Air", paramsB: 106, activeParamsB: 12, kvPer1kGB: 0.188, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/GLM-4.5-Air-GGUF:Q4_K_M", family: "GLM", useCase: "Strong open MoE for coding and agents that fits 128GB machines", quantNote: "~64 GB at Q4 with 12B active per token: runs well on 96–128GB Macs, DGX Spark, or 24–48GB GPUs with experts offloaded to RAM." },
  { slug: "sdxl", name: "Stable Diffusion XL 1.0 (Image)", shortName: "SDXL", paramsB: 2.6, kvPer1kGB: 0, encoderGB: 1.6, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI / Forge -> sd_xl_base_1.0.safetensors", family: "Stable Diffusion", useCase: "The most widely used local image model, with thousands of LoRAs and checkpoints", quantNote: "Runs in FP16 at ~7–8 GB with the refiner unloaded; 6GB cards work with --medvram, and 4GB cards with --lowvram at much lower speed." },
  { slug: "flux-2-dev", name: "FLUX.2 Dev (32B Image)", shortName: "FLUX.2 Dev", paramsB: 32, kvPer1kGB: 0, encoderGB: 14, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> flux2-dev Q4 GGUF + Mistral text encoder (fp8)", family: "FLUX.2", useCase: "Black Forest Labs' high-end image generation and editing model", quantNote: "The 32B transformer plus its 24B Mistral text encoder make it heavy: ~33 GB at Q4 with the encoder loaded. 24GB GPUs need the encoder offloaded to RAM; 16GB cards need Q3/Q2 GGUF and offload." },
  { slug: "qwen-image", name: "Qwen-Image 20B (Image)", shortName: "Qwen-Image", paramsB: 20.4, kvPer1kGB: 0, encoderGB: 8, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> qwen_image Q4_K_M GGUF + qwen_2.5_vl_7b fp8", family: "Qwen Image", useCase: "Open image model with excellent text rendering in English and Chinese", quantNote: "About 21 GB at Q4 with the Qwen2.5-VL text encoder loaded: 24GB GPUs run it natively, 12–16GB cards need encoder offload." },
  // Added daily by scripts/new_models_pipeline.py (GitHub Actions)
  ...(((autoModels as any).models ?? []) as ModelSpec[]).filter((m) => m && m.slug),
];

export const QUANT_OPTIONS = [
  { key: "Q4_K_M", label: "Q4_K_M (4-bit)", mult: 0.59 },
  { key: "Q5_K_M", label: "Q5_K_M (5-bit)", mult: 0.72 },
  { key: "Q8_0", label: "Q8_0 (8-bit)", mult: 1.06 },
  { key: "FP16", label: "FP16 / BF16 (16-bit)", mult: 2.02 },
] as const;

export const DEFAULT_ENCODER_GB = 2.8;

export function calcFootprint(model: ModelSpec, mult: number, ctxTokens = 8192) {
  let weightsGB = +(model.paramsB * mult).toFixed(1);
  if (model.type === "vid" && model.paramsB === 14.0) weightsGB = +(weightsGB + 2.4).toFixed(1);
  else if (model.type === "vid" && model.paramsB === 1.3) weightsGB = +(weightsGB + 4.8).toFixed(1);
  else if (model.type === "img") weightsGB = +(weightsGB + (model.encoderGB ?? DEFAULT_ENCODER_GB)).toFixed(1);

  const kvGB = model.type === "llm" ? +((ctxTokens / 1000) * model.kvPer1kGB).toFixed(2) : 0;
  const overheadGB = 0.8;
  const totalGB = +(weightsGB + kvGB + overheadGB).toFixed(1);
  return { weightsGB, kvGB, overheadGB, totalGB };
}

export function evaluatePair(hw: HardwareSpec, model: ModelSpec) {
  const q4 = calcFootprint(model, 0.59, 8192);
  const cudaBlocked = model.cudaOnly && hw.os !== "cuda";
  const fitsCleanly = !cudaBlocked && q4.totalGB <= hw.usableGB;
  const borderline = !cudaBlocked && !fitsCleanly && q4.totalGB <= hw.usableGB * 1.45;

  let verdict: "smooth" | "tight" | "oom" | "cuda_only" = "oom";
  if (cudaBlocked) verdict = "cuda_only";
  else if (fitsCleanly) verdict = "smooth";
  else if (borderline) verdict = "tight";

  let speedLabel = "";
  if (cudaBlocked) {
    speedLabel = "Unsupported (Requires NVIDIA CUDA)";
  } else if (model.type === "llm") {
    // For MoE models, token speed depends on active weights (plus small routing overhead), not total weights
    const activeWeightsGB = model.activeParamsB
      ? Math.max(1.8, +(model.activeParamsB * 0.59 * 1.35).toFixed(1))
      : Math.max(1.5, q4.weightsGB);
    const rawTps = Math.min(180, Math.max(2, Math.round((hw.bandwidthGBs * 0.72) / activeWeightsGB)));
    const tps = fitsCleanly ? rawTps : borderline ? Math.max(2, Math.round(rawTps * 0.22)) : 1;
    speedLabel = fitsCleanly ? `~${tps} tokens/sec` : `~${tps} tok/s (Offload/Swap)`;
  } else if (model.type === "img") {
    const sec = fitsCleanly
      ? Math.max(3, Math.round((q4.weightsGB * 140) / hw.bandwidthGBs))
      : Math.round((q4.weightsGB * 480) / hw.bandwidthGBs);
    speedLabel = fitsCleanly ? `~${sec}s per image` : `~${sec}s (Heavy offload)`;
  } else {
    speedLabel = fitsCleanly ? "~45–90s per 5s clip" : "High OOM risk on 5s clip";
  }

  const quantRows = QUANT_OPTIONS.map((q) => {
    const fp = calcFootprint(model, q.mult, 8192);
    const ok = !cudaBlocked && fp.totalGB <= hw.usableGB;
    const tight = !cudaBlocked && !ok && fp.totalGB <= hw.usableGB * 1.45;
    return {
      ...q,
      ...fp,
      status: cudaBlocked ? "CUDA Only" : ok ? "Fits Cleanly" : tight ? "Partial Offload" : "OOM",
    };
  });

  const ctxRows =
    model.type === "llm"
      ? [4096, 8192, 16384, 32768].map((ctx) => {
          const fp = calcFootprint(model, 0.59, ctx);
          return {
            ctxLabel: `${ctx / 1024}K`,
            ...fp,
            fits: !cudaBlocked && fp.totalGB <= hw.usableGB,
          };
        })
      : [];

  return { q4, verdict, speedLabel, quantRows, ctxRows };
}

export function getAlternatives(hw: HardwareSpec, currentModel: ModelSpec) {
  const candidates = MODEL_LIST.filter((m) => m.slug !== currentModel.slug)
    .map((m) => ({ model: m, ev: evaluatePair(hw, m) }))
    .filter((x) => x.ev.verdict === "smooth");

  const sameType = candidates.filter((x) => x.model.type === currentModel.type);
  const picked = (sameType.length >= 3 ? sameType : candidates)
    .sort((a, b) => b.model.paramsB - a.model.paramsB)
    .slice(0, 3);
  return picked;
}

export function getNeighborComparisons(hw: HardwareSpec, model: ModelSpec) {
  const list = [hw, ...hw.neighbors.map((s) => HARDWARE_LIST.find((h) => h.slug === s)).filter(Boolean) as HardwareSpec[]];
  return list.map((h) => ({ hw: h, ev: evaluatePair(h, model), isCurrent: h.slug === hw.slug }));
}

export function getActionPlan(hw: HardwareSpec, model: ModelSpec, verdict: "smooth" | "tight" | "oom" | "cuda_only", totalGB: number) {
  const deficit = +(totalGB - hw.usableGB).toFixed(1);
  if (verdict === "cuda_only") {
    return {
      title: `Why ${model.shortName} Fails on ${hw.shortName} & How to Run It`,
      steps: [
        `${model.shortName} relies on NVIDIA CUDA kernels and FlashAttention paths that do not execute natively on ${hw.os === "mac" ? "Apple Silicon Metal" : "CPU-only systems"}.`,
        `Option A (Fastest): Rent an on-demand RTX 3090 (24GB) or RTX 4090 on RunPod for ~$0.26–$0.39/hr with pre-built ComfyUI/Wan templates.`,
        `Option B (Local Alternative): Switch to a Metal/CPU-compatible model listed below, or upgrade to a discrete NVIDIA 12GB–16GB GPU.`,
      ],
      envCmd: "# RunPod / Linux CUDA Server Quickstart\npip install torch --index-url https://download.pytorch.org/whl/cu124\n" + model.ollamaCmd,
    };
  }
  if (verdict === "smooth") {
    return {
      title: `Optimal Setup for ${model.shortName} on ${hw.shortName}`,
      steps: [
        `Your ${hw.shortName} has ${(hw.usableGB - totalGB).toFixed(1)} GB of free headroom at Q4_K_M (8K context), keeping 100% of layers in fast memory.`,
        hw.tuningTip,
        model.type === "llm"
          ? `Enable Flash Attention and Q8_0 KV Cache to expand context length without triggering system RAM spill.`
          : `Keep background browser tabs or hardware-accelerated apps closed during batch renders to preserve VRAM stability.`,
      ],
      envCmd: model.type === "llm"
        ? `OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ${model.ollamaCmd}`
        : model.ollamaCmd,
    };
  }
  if (verdict === "tight") {
    return {
      title: `How to Fix Tight Memory (+${deficit} GB Over) on ${hw.shortName}`,
      steps: [
        `At 8K context, ${model.shortName} exceeds your ${hw.usableGB} GB usable ceiling by ${deficit} GB, forcing partial CPU/RAM offloading (~3–5x slower).`,
        model.type === "llm"
          ? `Drop context to 4,096 tokens and enable Q8_0 KV Cache—this immediately cuts ~0.5–1.5 GB of memory overhead.`
          : model.encoderGB
          ? `Enable --lowvram and offload the ~${model.encoderGB} GB text encoder to system RAM so only the diffusion transformer stays in VRAM.`
          : `Enable --lowvram and offload the T5 text encoder to system RAM (--t5_cpu) so only the diffusion UNet stays in VRAM.`,
        hw.os === "mac"
          ? `Close all Chromium/Electron apps on macOS and test Apple MLX (mlx-lm) so unified memory stays out of SSD swap.`
          : `Ensure you have at least 16GB–32GB of system RAM to absorb offloaded layers without crashing.`,
      ],
      envCmd: model.type === "llm"
        ? `OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ${model.ollamaCmd} # set /set parameter num_ctx 4096`
        : `${model.ollamaCmd} --lowvram`,
    };
  }
  return {
    title: `Out of Memory (+${deficit} GB Short): Realistic Workarounds`,
    steps: [
      `${model.shortName} requires ${totalGB} GB at Q4_K_M, which is ${deficit} GB above ${hw.shortName}'s ${hw.usableGB} GB usable limit. Forcing it locally causes CUDA OOM crashes or severe SSD swap freezing.`,
      `Workaround 1 (Best Local Choice): Drop down one parameter tier using the compatible models listed below—they run at full native speed on your ${hw.shortName}.`,
      `Workaround 2 (Cloud Burst): Rent a 24GB–48GB GPU on RunPod for pennies per hour only when you specifically need ${model.shortName}.`,
    ],
    envCmd: `# Do not force ${model.shortName} locally on ${hw.usableGB} GB.\n# Instead, test a smaller tier or run on a 24GB+ cloud GPU.`,
  };
}
