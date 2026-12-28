// Hand-written sections for tool pages, built around the queries each page already gets in Search Console
// (GSC 2026-09-20..12-26). Every figure comes from the official repo, model card or Hugging Face file listing
// named in `sources`; nothing here is our own benchmark. Checked 28 December 2026.
export type DeepDive = {
  id: string;
  h2: string;
  paras?: string[];
  table?: { head: string[]; rows: string[][]; note?: string };
  after?: string[];
};
export type ToolDeepDive = { sections: DeepDive[]; sources: Array<{ name: string; url: string }> };

export const TOOL_DEEP_DIVES: Record<string, ToolDeepDive> = {
  "wan2-2": {
    sections: [
      {
        id: "wan2-2-size",
        h2: "How big is Wan 2.2? Download size per model",
        paras: [
          "Wan 2.2 comes as three models, and the download depends on which one you use and whether you take the official files or the ComfyUI repackaged ones. The official repos ship full-precision weights; ComfyUI's copies are smaller because the text encoder and the 14B models come in FP8.",
        ],
        table: {
          head: ["Model and source", "Diffusion model", "Text encoder (UMT5-XXL)", "VAE", "Total download"],
          rows: [
            ["TI2V-5B, official repo (bf16)", "20.0 GB (3 files)", "11.4 GB", "2.8 GB", "about 34 GB"],
            ["TI2V-5B, ComfyUI repackaged", "10.0 GB (fp16)", "6.7 GB (fp8)", "1.4 GB", "about 18 GB"],
            ["T2V-A14B, ComfyUI fp8", "2 × 14.3 GB (high- and low-noise)", "6.7 GB (fp8)", "0.25 GB (Wan 2.1 VAE)", "about 36 GB"],
            ["I2V-A14B, ComfyUI fp8", "2 × 14.3 GB", "6.7 GB (fp8)", "0.25 GB", "about 36 GB"],
            ["T2V-A14B, ComfyUI fp16", "2 × 28.6 GB", "11.4 GB (fp16)", "0.25 GB", "about 69 GB"],
          ],
          note: "Decimal GB, from the Hugging Face file listings of Wan-AI/Wan2.2-TI2V-5B and Comfy-Org/Wan_2.2_ComfyUI_Repackaged.",
        },
        after: [
          "The A14B models are two files because they are a mixture of two 14B experts: a high-noise expert for the early denoising steps and a low-noise expert for the late ones. Only one runs at a time, but you need both on disk, which is why the 14B download is roughly double.",
          "GGUF builds of the 5B transformer (QuantStack) range from 1.85 GB at Q2_K to about 3 GB at Q4_0. You still need the text encoder and VAE on top.",
        ],
      },
      {
        id: "wan2-2-requirements",
        h2: "Wan 2.2 PC requirements",
        table: {
          head: ["", "TI2V-5B", "T2V-A14B / I2V-A14B"],
          rows: [
            ["Official single-GPU minimum", "24GB VRAM (RTX 4090), with --offload_model True --convert_model_dtype --t5_cpu", "No consumer figure; single GPU needs --offload_model True --convert_model_dtype"],
            ["Resolution", "720P only: 1280×704 or 704×1280, 24 fps", "480P and 720P"],
            ["Speed stated by Wan-AI", "5-second 720P clip in under 9 minutes on one consumer GPU", "Not stated for consumer GPUs"],
            ["Disk", "about 18–34 GB", "about 36 GB (fp8) to 69 GB (fp16)"],
          ],
        },
        after: [
          "System RAM matters because --t5_cpu moves the 11.4 GB text encoder off the GPU and into RAM; with ComfyUI's offloading on top, 32 GB of RAM is a sensible floor. On a 16GB card the 5B model (10 GB in fp16) fits with room for activations, while each 14.3 GB FP8 expert of the A14B models leaves almost nothing spare, so expect ComfyUI to offload or switch to a Q4–Q5 GGUF build.",
        ],
      },
    ],
    sources: [
      { name: "Wan-AI/Wan2.2-TI2V-5B model card and files", url: "https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B" },
      { name: "Comfy-Org/Wan_2.2_ComfyUI_Repackaged files", url: "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged" },
      { name: "QuantStack/Wan2.2-TI2V-5B-GGUF files", url: "https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF" },
    ],
  },

  "wan2-1": {
    sections: [
      {
        id: "wan2-1-sizes",
        h2: "Wan 2.1 VRAM and download size by model",
        paras: [
          "Wan 2.1 has a small 1.3B text-to-video model and several 14B models. The 1.3B model is the one that fits ordinary GPUs: Wan-AI states it needs only 8.19 GB of VRAM and makes a 5-second 480P video on an RTX 4090 in about 4 minutes, without quantization.",
        ],
        table: {
          head: ["Model", "Resolution", "ComfyUI file (fp16)", "ComfyUI file (fp8)", "VRAM"],
          rows: [
            ["T2V-1.3B", "480P (720P possible, less stable)", "2.84 GB", "–", "8.19 GB official"],
            ["T2V-14B", "480P and 720P", "28.6 GB", "14.3 GB", "No consumer figure; needs offloading below 24GB"],
            ["I2V-14B 480P / 720P", "480P or 720P", "32.8 GB", "16.4 GB", "No consumer figure"],
            ["FLF2V-14B (first and last frame)", "720P", "32.8 GB", "16.4 GB", "No consumer figure"],
            ["VACE-1.3B (editing)", "480P", "4.31 GB", "–", "No figure"],
          ],
          note: "File sizes from Comfy-Org/Wan_2.1_ComfyUI_repackaged. Every model also needs the UMT5-XXL text encoder (6.7 GB in fp8) and the 0.25 GB Wan 2.1 VAE.",
        },
        after: [
          "If the 1.3B model runs out of memory, Wan-AI's own fix is --offload_model True with --t5_cpu, which keeps the text encoder in system RAM. For the 14B models on one GPU the official instructions also use --offload_model True; in ComfyUI the FP8 files are the practical choice on 16–24GB cards.",
          "Wan 2.1 is still the lighter option: Wan 2.2's smallest model is 5B and only runs at 720P. See the Wan 2.2 vs Wan 2.1 comparison for the trade-off.",
        ],
      },
    ],
    sources: [
      { name: "Wan-AI/Wan2.1-T2V-1.3B model card", url: "https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B" },
      { name: "Comfy-Org/Wan_2.1_ComfyUI_repackaged files", url: "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged" },
    ],
  },

  "ltx-video": {
    sections: [
      {
        id: "ltx-versions",
        h2: "Which LTX model are you running? VRAM depends on it",
        paras: [
          "\"LTX\" now covers two very different generations. The original LTX-Video 0.9.x models (2B and 13B, 2024–2025) are small enough for 8–12GB cards. LTX-2 (January 2026), LTX-2.3 (March 2026) and LTX-2.5 (August 2026) are 19–22B audio-video models, and Lightricks' own ComfyUI nodes ask for a 32GB+ GPU.",
        ],
        table: {
          head: ["Model", "Size", "Main file", "Official hardware note"],
          rows: [
            ["LTX-Video 0.9.x 2B (distilled, fp8)", "2B", "not listed", "No GB figure; Lightricks lists the 2B distilled build for light VRAM use"],
            ["LTX-Video 0.9.8 13B (dev, distilled, fp8)", "13B", "not listed", "\"Requires more VRAM\" than 2B"],
            ["LTX-2.3 dev / distilled (bf16)", "22B", "46.1 GB", "32GB+ VRAM, 100GB+ free disk (ComfyUI-LTXVideo)"],
            ["LTX-2.3 dev / distilled (fp8)", "22B", "29.1 / 29.5 GB", "Same 32GB+ guidance"],
            ["LTX-2.3 extras", "–", "distilled LoRA 7.6 GB, upscalers 0.3–1.1 GB", "Text encoder is Gemma 3 12B, a separate download"],
          ],
          note: "File sizes from the Hugging Face listings of Lightricks/LTX-2.3 and Lightricks/LTX-2.3-fp8. LTX-2.5 appears in Lightricks' ComfyUI workflows, but the ComfyUI README lists no LTX-2.5 checkpoint.",
        },
        after: [
          "So an 8GB or 12GB GPU means the LTX-Video 0.9.x 2B model, not LTX-2.3: even the FP8 LTX-2.3 checkpoint is 29 GB, larger than a 24GB card, and only fits with offloading to system RAM.",
          "Lightricks' low-VRAM loader nodes (low_vram_loaders.py) handle execution order and offloading so that generation fits in 32GB of VRAM. If ComfyUI still runs out of memory, start it with --reserve-vram 5 (the number is in GB) to keep headroom for the OS and other apps.",
        ],
      },
    ],
    sources: [
      { name: "Lightricks/ComfyUI-LTXVideo README", url: "https://github.com/Lightricks/ComfyUI-LTXVideo" },
      { name: "Lightricks/LTX-2.3 files", url: "https://huggingface.co/Lightricks/LTX-2.3" },
      { name: "Lightricks/LTX-2.3-fp8 files", url: "https://huggingface.co/Lightricks/LTX-2.3-fp8" },
      { name: "Lightricks/LTX-Video model card (0.9.x)", url: "https://huggingface.co/Lightricks/LTX-Video" },
    ],
  },

  "kokoro-tts": {
    sections: [
      {
        id: "kokoro-requirements",
        h2: "Kokoro TTS system requirements and storage",
        paras: [
          "Kokoro is an 82-million-parameter text-to-speech model under the Apache-2.0 license. The v1.0 release covers 8 languages and 54 voices. Its weights file, kokoro-v1_0.pth, is 327 MB, so the model itself is tiny; the largest part of an install is usually PyTorch, which takes a few hundred MB for the CPU build and a few GB with CUDA.",
        ],
        table: {
          head: ["", "Kokoro-82M"],
          rows: [
            ["Model file", "327 MB (kokoro-v1_0.pth), voices downloaded separately"],
            ["GPU", "Not required; the model card gives no GPU or CPU minimum"],
            ["RAM", "No official figure; the weights take about 330 MB, so 4 GB is plenty for short clips"],
            ["Install", "pip install kokoro>=0.9.2 soundfile, plus the espeak-ng system package"],
            ["Languages / voices", "8 languages, 54 voices (v1.0)"],
            ["License", "Apache-2.0, commercial use allowed"],
          ],
        },
        after: [
          "Running Kokoro offline: the first run downloads the model and the voice you pick from Hugging Face into your local cache. After that it works without internet; set HF_HUB_OFFLINE=1 so the library uses the cached files instead of checking for updates. Install espeak-ng from your package manager before going offline, because it is a system dependency rather than a Python package.",
        ],
      },
    ],
    sources: [
      { name: "hexgrad/Kokoro-82M model card", url: "https://huggingface.co/hexgrad/Kokoro-82M" },
      { name: "hexgrad/Kokoro-82M files", url: "https://huggingface.co/hexgrad/Kokoro-82M/tree/main" },
    ],
  },

  "instantmesh": {
    sections: [
      {
        id: "instantmesh-setup",
        h2: "What InstantMesh downloads and needs",
        paras: [
          "InstantMesh (Tencent ARC, Apache-2.0) turns one image into a 3D mesh in two stages: a fine-tuned Zero123++ model generates multiple views, then a sparse-view reconstruction model builds the mesh. The paper reports meshes in about 10 seconds on the authors' hardware. The repo gives no VRAM figure; it only offers to split the demo across two GPUs to save memory.",
        ],
        table: {
          head: ["File", "Size", "Used for"],
          rows: [
            ["diffusion_pytorch_model.bin", "1.73 GB", "Custom Zero123++ UNet (multi-view generation)"],
            ["instant_mesh_large.ckpt", "1.51 GB", "Default mesh reconstruction model"],
            ["instant_mesh_base.ckpt", "1.25 GB", "Smaller mesh model"],
            ["instant_nerf_large.ckpt / instant_nerf_base.ckpt", "1.51 / 1.25 GB", "NeRF variants"],
          ],
          note: "From the TencentARC/InstantMesh Hugging Face listing (7.27 GB for all variants). The default config only needs the UNet and instant_mesh_large; the scripts download them on first run, or you can place them in ckpts/.",
        },
        after: [
          "Requirements from the repo: Python 3.10+, PyTorch 2.1+, CUDA 12.1+ and a matching xformers build (0.0.22.post7 for the tested PyTorch). Run python app.py for the Gradio demo or python run.py configs/instant-mesh-large.yaml image.png for the command line.",
          "By default the output is an .obj mesh with vertex colours. Add --export_texmap for a textured mesh, which takes longer, and --no_rembg if your image already has a transparent background. A ComfyUI node (ComfyUI-InstantMesh) is listed in the repo as well.",
        ],
      },
    ],
    sources: [
      { name: "TencentARC/InstantMesh on GitHub", url: "https://github.com/TencentARC/InstantMesh" },
      { name: "TencentARC/InstantMesh files on Hugging Face", url: "https://huggingface.co/TencentARC/InstantMesh" },
      { name: "InstantMesh paper (arXiv 2404.07191)", url: "https://arxiv.org/abs/2404.07191" },
    ],
  },
};
