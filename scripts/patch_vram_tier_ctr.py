import pathlib
import shutil
import sys

TARGET = pathlib.Path("src/pages/vram/[tier].astro")
shutil.copy2(TARGET, str(TARGET) + ".bak")
text = TARGET.read_text(encoding="utf-8")

old_block = """const finalVramTitle = is6GB
  ? "Best Local AI for 6GB VRAM (2026): LLMs, SDXL, 3D & Whisper"
  : isCpuOnly
  ? "Best Local AI for 0GB VRAM & 8GB RAM (2026): Run on CPU"
  : is8GB
  ? "Best Local AI for 8GB VRAM (2026): LLMs, SDXL, FLUX & Video"
  : null;
const finalVramDesc = is6GB
  ? "Best local AI tools for 6GB VRAM GPUs (RTX 3060 Laptop, RTX 2060, GTX 1660 Super): run 7B–9B LLMs, SDXL, TripoSR 3D and Whisper offline."
  : isCpuOnly
  ? "Run Ollama and offline AI tools with 0GB VRAM on 8–16GB RAM. Compare CPU-ready LLMs (Qwen 3 4B, Llama 3.2 3B), Whisper.cpp and local automation."
  : is8GB
  ? "Best offline AI tools for 8GB VRAM GPUs (RTX 4060, 3060 Ti, 3070): what fits for 8B–14B LLMs, SDXL, quantized FLUX, Whisper and local video."
  : null;"""

new_block = """const finalVramTitle = is6GB
  ? "Best Local AI for 6GB VRAM (2026): Qwen 3.5, Gemma 4 & SDXL"
  : isCpuOnly
  ? "Best Local AI for 0GB VRAM & 8GB RAM (2026): Run on CPU"
  : is8GB
  ? "Best Local AI for 8GB VRAM (2026): Qwen 3.5, Gemma 4 & FLUX"
  : null;
const finalVramDesc = is6GB
  ? "Tested 2026 local AI for 6GB VRAM GPUs (RTX 3060 Laptop, RTX 2060): run Qwen 3.5 4B (2.55 GB), Gemma 4 E4B (3.93 GB), SDXL & Whisper offline."
  : isCpuOnly
  ? "Run Ollama and offline AI tools with 0GB VRAM on 8–16GB RAM. Compare CPU-ready LLMs (Qwen 3.5 4B, Gemma 4 E2B), Whisper.cpp and local tools."
  : is8GB
  ? "Tested 2026 local AI for 8GB VRAM GPUs (RTX 4060, 3060 Ti, 3070): exact fit for Qwen 3.5 9B, Qwen3-VL 8B, Gemma 4 E4B, quantized FLUX & SDXL."
  : null;"""

if old_block not in text:
    print("Khong tim thay khoi finalVramTitle trong [tier].astro")
    sys.exit(1)

TARGET.write_text(text.replace(old_block, new_block, 1), encoding="utf-8")
print("Da nang cap Title & Meta cho /vram/6gb/, /vram/8gb/ va /vram/cpu-only/")
