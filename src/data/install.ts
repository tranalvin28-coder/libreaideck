// Short install paths for the most-visited tools. Commands follow each project's README;
// projects change often, so every block links back to the official instructions.
export type InstallGuide = { steps: { label: string; code?: string; text?: string }[]; firstRun?: string };
export const INSTALL: Record<string, InstallGuide> = {
  "open-webui": { steps: [
    { label: "Docker (with Ollama already running)", code: "docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main" },
    { label: "Python alternative", code: "pip install open-webui\nopen-webui serve" },
  ], firstRun: "Open http://localhost:3000 (Docker) or http://localhost:8080 (pip), create the first admin account, then pick an Ollama model." },
  vllm: { steps: [
    { label: "Linux with an NVIDIA GPU", code: "pip install vllm" },
    { label: "Start an OpenAI-compatible server", code: "vllm serve Qwen/Qwen2.5-7B-Instruct-AWQ" },
  ], firstRun: "The server listens on http://localhost:8000/v1, so OpenAI SDK clients work by changing the base URL." },
  "text-generation-webui": { steps: [
    { label: "Portable build (easiest)", text: "Download the portable zip for your OS from the GitHub Releases page, extract it and run the start script." },
    { label: "Full install", code: "git clone https://github.com/oobabooga/text-generation-webui\ncd text-generation-webui\n./start_linux.sh   # or start_windows.bat / start_macos.sh" },
  ], firstRun: "Open http://127.0.0.1:7860, put a GGUF file in user_data/models and load it from the Model tab." },
  ollama: { steps: [
    { label: "macOS / Windows", text: "Download the installer from ollama.com/download and run it." },
    { label: "Linux", code: "curl -fsSL https://ollama.com/install.sh | sh" },
    { label: "Run your first model", code: "ollama run llama3.2" },
  ], firstRun: "The first run downloads the model (about 2 GB for Llama 3.2 3B), then chat works fully offline." },
  "llama-cpp": { steps: [
    { label: "macOS / Linux (Homebrew)", code: "brew install llama.cpp" },
    { label: "Windows", text: "Download a prebuilt zip from the GitHub Releases page (pick the CUDA build for NVIDIA cards)." },
    { label: "Run a GGUF model from Hugging Face", code: "llama-cli -hf ggml-org/gemma-3-1b-it-GGUF" },
  ] },
  comfyui: { steps: [
    { label: "Easiest (Windows / macOS)", text: "Install ComfyUI Desktop from comfy.org/download." },
    { label: "Manual install", code: "git clone https://github.com/Comfy-Org/ComfyUI\ncd ComfyUI\npip install -r requirements.txt\npython main.py" },
  ], firstRun: "Open http://127.0.0.1:8188 in your browser and put checkpoints in models/checkpoints." },
  fooocus: { steps: [
    { label: "Windows", text: "Download the 7z package from the GitHub Releases page, extract it and run run.bat." },
    { label: "Linux / macOS", code: "git clone https://github.com/lllyasviel/Fooocus\ncd Fooocus\npip install -r requirements_versions.txt\npython entry_with_update.py" },
  ], firstRun: "The first launch downloads the default SDXL model (several GB) before the web UI opens." },
  sillytavern: { steps: [
    { label: "Requirement", text: "Install Node.js (LTS) first." },
    { label: "Install and start", code: "git clone https://github.com/SillyTavern/SillyTavern -b release\ncd SillyTavern\n./start.sh   # Windows: Start.bat" },
  ], firstRun: "SillyTavern is only the interface: connect it to a local backend such as Ollama, KoboldCpp or llama.cpp." },
  perplexica: { steps: [
    { label: "Requirement", text: "Docker, plus a local model server such as Ollama." },
    { label: "Install", text: "Clone the repository and start it with Docker as described in the README, then open http://localhost:3000." },
  ] },
  instantmesh: { steps: [
    { label: "Install (Python 3.10, CUDA)", code: "git clone https://github.com/TencentARC/InstantMesh\ncd InstantMesh\npip install -r requirements.txt\npython app.py" },
  ], firstRun: "app.py starts a Gradio demo; model weights download from Hugging Face on first run." },
  "hunyuan3d-2": { steps: [
    { label: "Install (CUDA GPU)", code: "git clone https://github.com/Tencent/Hunyuan3D-2\ncd Hunyuan3D-2\npip install -r requirements.txt\npip install -e .\npython gradio_app.py" },
  ], firstRun: "Texture generation needs extra compiled extensions; shape-only generation is lighter on VRAM." },
  "wan2-1": { steps: [
    { label: "Install", code: "git clone https://github.com/Wan-Video/Wan2.1\ncd Wan2.1\npip install -r requirements.txt" },
    { label: "Low-VRAM text-to-video (1.3B model)", code: "python generate.py --task t2v-1.3B --size 832*480 --ckpt_dir ./Wan2.1-T2V-1.3B --offload_model True --t5_cpu --prompt \"a cat surfing\"" },
  ], firstRun: "Download the Wan2.1-T2V-1.3B weights from Hugging Face first; offloading lets it fit on 8GB cards at the cost of speed." },
  triposr: { steps: [
    { label: "Install (after PyTorch)", code: "git clone https://github.com/VAST-AI-Research/TripoSR\ncd TripoSR\npip install -r requirements.txt\npython gradio_app.py" },
  ] },
  "real-esrgan": { steps: [
    { label: "Easiest (no Python)", text: "Download the portable realesrgan-ncnn-vulkan build from the GitHub Releases page; it works on NVIDIA, AMD and Intel GPUs." },
    { label: "Upscale an image 4x", code: "realesrgan-ncnn-vulkan -i input.jpg -o output.png -n realesrgan-x4plus" },
  ] },
  "whisper-cpp": { steps: [
    { label: "Build and download a model", code: "git clone https://github.com/ggml-org/whisper.cpp\ncd whisper.cpp\nsh ./models/download-ggml-model.sh base.en\ncmake -B build && cmake --build build -j --config Release" },
    { label: "Transcribe", code: "./build/bin/whisper-cli -f samples/jfk.wav" },
  ] },
  "flux-1-schnell": { steps: [
    { label: "Easiest way to run it", text: "Use ComfyUI or SwarmUI and load a FLUX.1 Schnell checkpoint. On 8GB cards pick an FP8 or GGUF Q4 version to stay inside VRAM." },
  ] },
  "ltx-video": { steps: [
    { label: "Install", code: "git clone https://github.com/Lightricks/LTX-Video\ncd LTX-Video\npip install -e .[inference-script]" },
    { label: "Or use ComfyUI", text: "LTX-Video also runs inside ComfyUI with the official LTX nodes, which is easier on low-VRAM cards." },
  ] },
  swarmui: { steps: [
    { label: "Windows", text: "Download install-windows.bat from the GitHub repository and run it; it sets everything up and opens the UI." },
    { label: "Linux / macOS", text: "Use the install-linux.sh or install-mac.sh script from the repository." },
  ] },
  "kokoro-tts": { steps: [
    { label: "Install", code: "pip install kokoro soundfile" },
    { label: "Linux requirement", code: "sudo apt-get install espeak-ng" },
  ], firstRun: "Kokoro is an 82M-parameter model, so it runs on CPU; a GPU is optional." },
};

// Representative GPUs per VRAM size, used for the "which GPUs can run it" table.
export const GPU_TIERS: { vram: number; gpus: string }[] = [
  { vram: 4, gpus: "GTX 1650, RTX 3050 Laptop" },
  { vram: 6, gpus: "RTX 2060, RTX 3060 Laptop, GTX 1660 Super" },
  { vram: 8, gpus: "RTX 3060 Ti, RTX 3070, RTX 4060" },
  { vram: 12, gpus: "RTX 3060 12GB, RTX 4070" },
  { vram: 16, gpus: "RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 5070 Ti" },
  { vram: 24, gpus: "RTX 3090, RTX 4090" },
];
