import pathlib
import shutil
import sys

TARGET = pathlib.Path("src/data/canMatrix.ts")
if not TARGET.exists():
    print("Khong tim thay src/data/canMatrix.ts")
    sys.exit(1)

shutil.copy2(TARGET, "src/data/canMatrix.ts.bak")
text = TARGET.read_text(encoding="utf-8")

NEW_MODELS = [
    (
        "qwen-3-5-4b",
        """  { slug: "qwen-3-5-4b", name: "Qwen 3.5 4B Instruct", shortName: "Qwen 3.5 4B", paramsB: 4.2, kvPer1kGB: 0.045, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3.5:4b", mlxCmd: "mlx_lm.generate --model mlx-community/Qwen3.5-4B-4bit --prompt 'Hello'", family: "Qwen 3.5", useCase: "Ultra-lightweight local chat, extraction, and coding for 4GB–6GB GPUs and 8GB Macs", quantNote: "Verified Q4_K_M GGUF weights take 2.55 GiB (IQ4_XS 2.31 GiB, Q8_0 4.17 GiB) with 256K native context, fitting comfortably inside 4GB–6GB VRAM GPUs and 8GB unified memory Macs." },""",
    ),
    (
        "gemma-4-e2b",
        """  { slug: "gemma-4-e2b", name: "Gemma 4 E2B (Edge Multimodal)", shortName: "Gemma 4 E2B", paramsB: 4.6, activeParamsB: 2.3, kvPer1kGB: 0.04, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:e2b", family: "Gemma 4", useCase: "Fast on-device multimodal assistant built for 4GB VRAM laptops and 8GB Macs", quantNote: "Stores 4.6B total parameters with ~2.3B effective active weights; 3-bit/4-bit GGUF builds sit around 2.1–2.7 GiB, leaving room for 8K–16K context on 4GB–6GB cards." },""",
    ),
    (
        "gemma-4-e4b",
        """  { slug: "gemma-4-e4b", name: "Gemma 4 E4B (Edge Multimodal)", shortName: "Gemma 4 E4B", paramsB: 7.5, activeParamsB: 4.5, kvPer1kGB: 0.06, type: "llm", cudaOnly: false, ollamaCmd: "ollama run gemma4:e4b", family: "Gemma 4", useCase: "Compact local reasoning, vision, and audio-capable assistant for 6GB–8GB GPUs", quantNote: "7.5B total parameters (~4.5B effective); Q4_0 GGUF weighs 3.93 GiB, running cleanly on 6GB–8GB VRAM GPUs and 8GB–16GB Macs without CPU offload." },""",
    ),
    (
        "qwen-3-vl-8b",
        """  { slug: "qwen-3-vl-8b", name: "Qwen3-VL 8B Instruct (Vision)", shortName: "Qwen3-VL 8B", paramsB: 8.2, kvPer1kGB: 0.075, type: "llm", cudaOnly: false, ollamaCmd: "ollama run qwen3-vl:8b", family: "Qwen 3", useCase: "Local OCR, screenshot analysis, and document vision on consumer 8GB–12GB GPUs", quantNote: "Verified Q4_K_M GGUF weights are 4.68 GiB (Q8_0 8.11 GiB) plus ~0.8 GiB for the mmproj vision encoder; fits 8GB GPUs at 4K–8K context and 12GB GPUs with full headroom." },""",
    ),
    (
        "ornith-1-5-9b",
        """  { slug: "ornith-1-5-9b", name: "Ornith 1.5 9B", shortName: "Ornith 1.5 9B", paramsB: 9.2, kvPer1kGB: 0.065, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ornith-ai/Ornith-1.5-9B-GGUF:Q4_K_M", family: "Ornith 1.5", useCase: "High-throughput 9B general assistant and coding model for 8GB–12GB VRAM", quantNote: "Verified Q4_K_M GGUF takes 5.38 GiB (Q5_K_M 6.19 GiB, Q8_0 9.11 GiB) with 256K native context; runs smoothly on RTX 4060 8GB at 8K context or RTX 3060 12GB at Q5_K_M." },""",
    ),
    (
        "qwen-image-2-1-turbo",
        """  { slug: "qwen-image-2-1-turbo", name: "Qwen-Image 2.1 Turbo (7B Image)", shortName: "Qwen-Image 2.1 Turbo", paramsB: 7.1, kvPer1kGB: 0, type: "img", cudaOnly: false, ollamaCmd: "ComfyUI -> Qwen-Image-2.1-Turbo-Q4_K_M.gguf", family: "Qwen Image", useCase: "Fast few-step local text-to-image with crisp typography on 8GB–12GB GPUs", quantNote: "Verified 7.1B DiT backbone is 3.91 GiB in Q4_K_M (7.12 GiB in Q8_0); with text encoder and VAE loaded, 12GB GPUs run natively while 8GB cards need CPU text-encoder offload." },""",
    ),
    (
        "inkling-2-mini",
        """  { slug: "inkling-2-mini", name: "Inkling 2 Mini 26B", shortName: "Inkling 2 Mini", paramsB: 26.1, kvPer1kGB: 0.09, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Inkling-2-Mini-GGUF:UD-Q4_K_M", family: "Inkling 2", useCase: "Long-context (1M native) local writing, analysis, and agent tasks on 24GB GPUs", quantNote: "Verified UD-Q4_K_M is 15.47 GiB (UD-IQ4_XS 14.65 GiB, UD-Q3_K_XL 12.70 GiB); 16GB cards require Q3_K_XL or partial offload, while 24GB GPUs run Q4_K_M natively." },""",
    ),
    (
        "qwen-3-8-27b",
        """  { slug: "qwen-3-8-27b", name: "Qwen 3.8 27B (Dense)", shortName: "Qwen 3.8 27B", paramsB: 27.3, kvPer1kGB: 0.1, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf unsloth/Qwen3.8-27B-GGUF:UD-Q4_K_M", family: "Qwen 3.8", useCase: "Flagship single-GPU 27B coding, reasoning, and 256K-context workflows", quantNote: "Verified UD-Q4_K_M weighs 15.43 GiB (UD-IQ4_XS 13.37 GiB, Q8_0 27.05 GiB); fits cleanly on RTX 3090/4090 24GB and 32GB Macs, while 16GB GPUs must drop to IQ4_XS/Q3_K_XL." },""",
    ),
    (
        "artemis-31b",
        """  { slug: "artemis-31b", name: "Artemis 31B v1.2", shortName: "Artemis 31B", paramsB: 30.7, kvPer1kGB: 0.11, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf bartowski/TheDrummer_Artemis-31B-v1.2-GGUF:Q4_K_M", family: "Artemis", useCase: "Creative long-form writing and roleplay on 24GB consumer GPUs", quantNote: "Verified Q4_K_M GGUF is 18.18 GiB (IQ4_XS 16.05 GiB, Q5_K_M 21.89 GiB); built for 24GB GPUs or 32GB Macs at 8K–16K context with Q8_0 KV cache." },""",
    ),
    (
        "ornith-1-5-35b-a3b",
        """  { slug: "ornith-1-5-35b-a3b", name: "Ornith 1.5 35B-A3B (MoE · 3B Active)", shortName: "Ornith 1.5 35B-A3B", paramsB: 35.5, activeParamsB: 3.0, kvPer1kGB: 0.05, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ornith-ai/Ornith-1.5-35B-A3B-GGUF:Q4_K_M", family: "Ornith 1.5", useCase: "High-speed sparse MoE coding and chat with 35B knowledge on 24GB GPUs", quantNote: "Verified Q4_K_M is 20.22 GiB (Q5_K_M 23.61 GiB) with only ~3B active parameters per token—fits 24GB GPUs at 8K context and generates at small-model speed." },""",
    ),
    (
        "qwen-3-8-flash-next",
        """  { slug: "qwen-3-8-flash-next", name: "Qwen 3.8 Flash Next (177B MoE)", shortName: "Qwen 3.8 Flash Next", paramsB: 176.9, activeParamsB: 12.0, kvPer1kGB: 0.08, type: "llm", cudaOnly: false, ollamaCmd: "llama-cli -hf ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF:IQ2_XS", family: "Qwen 3.8", useCase: "Frontier-scale 177B open-weight MoE for multi-GPU rigs, 128GB Macs, or Cloud GPUs", quantNote: "Full 176.9B checkpoint needs ~104 GB at standard Q4 or 61.9–70.6 GiB in 2-bit/3-bit GSQ quants; impossible on single consumer cards—use dual/quad 24GB–32GB GPUs or rent Cloud A100/H100." },""",
    ),
]

NEW_GOLDEN = [
    # Radar Batch 1 — High-Intent Low VRAM & 24GB/Cloud Pairs (25)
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
    "rtx-4090-24gb-run-qwen-4-35b-a3b",
    "rtx-5090-32gb-run-qwen-4-35b-a3b",
    "macbook-pro-24gb-run-qwen-4-35b-a3b",
]

# 1. Inject models after cogvideox-5b
models_to_add = [line for slug, line in NEW_MODELS if f'slug: "{slug}"' not in text]
anchor_model = 'slug: "cogvideox-5b"'
if anchor_model not in text:
    print("Khong tim thay diem neo cogvideox-5b trong MODEL_LIST")
    sys.exit(1)

if models_to_add:
    lines = text.splitlines()
    out_lines = []
    inserted = False
    for line in lines:
        out_lines.append(line)
        if not inserted and anchor_model in line:
            out_lines.append("  // --- RADAR 2026 BATCH 1 (11 VERIFIED HF GGUF MODELS) ---")
            out_lines.extend(models_to_add)
            inserted = True
    text = "\n".join(out_lines) + "\n"

# 2. Inject golden slugs at top of GOLDEN_SLUGS
golden_to_add = [g for g in NEW_GOLDEN if f'"{g}"' not in text]
anchor_golden = "export const GOLDEN_SLUGS = new Set<string>(["
if anchor_golden not in text:
    print("Khong tim thay GOLDEN_SLUGS")
    sys.exit(1)

if golden_to_add:
    block = (
        anchor_golden
        + "\n  // --- RADAR 2026 BATCH 1 (HIGH-DEMAND GGUF PAIRS) ---\n"
        + "\n".join(f'  "{g}",' for g in golden_to_add)
    )
    text = text.replace(anchor_golden, block, 1)

TARGET.write_text(text, encoding="utf-8")
print(f"Da bom +{len(models_to_add)} model moi va +{len(golden_to_add)} cap GOLDEN_SLUGS vao {TARGET}")
