export interface ToolWorkflowCard {
  heading: string;
  body: string;
}

export interface ToolWorkflowProfile {
  sectionTitle: string;
  intro: string;
  cards: [ToolWorkflowCard, ToolWorkflowCard, ToolWorkflowCard];
}

export interface ToolMetaInput {
  slug: string;
  name: string;
  category?: string;
  license?: string;
  min_vram_gb?: number;
  min_ram_gb?: number;
  runs_offline?: boolean;
  requires_signup?: boolean;
  platforms?: string[];
  alternatives?: string[];
  tags?: string[];
  short_description?: string;
}

const CUSTOM_PROFILES: Record<string, ToolWorkflowProfile> = {
  "ollama": {
    sectionTitle: "Practical Ollama Deployment Patterns",
    intro: "Ollama acts as a lightweight Go-based daemon around llama.cpp, making it the default local model server for CLI users, Docker stacks, and IDE coding extensions.",
    cards: [
      { heading: "Single-Command Model Switching", body: "Pull quantized GGUF weights from the official registry or directly via hf.co/ repositories without manually compiling CUDA kernels or managing Python virtual environments." },
      { heading: "OpenAI-Compatible Local API", body: "Expose port 11434 to feed Open WebUI, OpenCode, Continue, or custom Python scripts using standard /v1/chat/completions payloads with zero token billing." },
      { heading: "KV Cache & Flash Attention Control", body: "Set OLLAMA_FLASH_ATTENTION=1 and OLLAMA_KV_CACHE_TYPE=q8_0 to double usable context length on 8GB–16GB GPUs before layers spill into system RAM." }
    ]
  },
  "lm-studio": {
    sectionTitle: "Where LM Studio Fits Best in a Local AI Stack",
    intro: "LM Studio removes terminal friction by pairing a visual Hugging Face GGUF/MLX browser with live GPU offload sliders and a built-in headless API server.",
    cards: [
      { heading: "Visual VRAM & Layer Tuning", body: "Inspect exact GGUF quantization compatibility before downloading, then adjust GPU offload layers, context length, and KV Cache precision directly in the Load panel." },
      { heading: "Native Apple Silicon MLX Engine", body: "On M1–M4 Macs, switch seamlessly from llama.cpp GGUF to native 4-bit MLX weights to cut Unified Memory overhead and boost generation speed by 30%–80%." },
      { heading: "Structured Output & Local Server", body: "Run the background lms server to power local RAG pipelines, coding agents, or JSON schema extraction without leaving the desktop app open." }
    ]
  },
  "jan": {
    sectionTitle: "Real-World Desktop Workflows for Jan",
    intro: "Jan targets users who want a clean, ChatGPT-like desktop application that stores conversations as plain local files and runs smoothly on modest laptops without CLI setup.",
    cards: [
      { heading: "Zero-Terminal Installation", body: "Download a single installer for Windows, macOS, or Linux and start chatting with bundled 3B–9B models in minutes—no Docker, Python, or CUDA toolkit debugging required." },
      { heading: "Local-First Thread Storage", body: "All chat histories, assistant presets, and model weights live in a transparent local folder on your drive, making backups and strict air-gapped privacy trivial." },
      { heading: "Hybrid Local + Remote Switching", body: "Keep sensitive drafts on local llama.cpp weights while optionally routing complex queries to external OpenAI-compatible endpoints from the same unified sidebar." }
    ]
  },
  "aider": {
    sectionTitle: "How Developers Use Aider Inside Git Repositories",
    intro: "Aider is a terminal-native pair programmer engineered around Git diffs and tree-sitter repository maps rather than copy-pasting code snippets from a web chat.",
    cards: [
      { heading: "Automatic Git Commits & Diffs", body: "Every accepted edit is written directly to disk and committed with a descriptive message, letting you review changes with git diff or revert instantly via /undo." },
      { heading: "Repo-Map Context Compression", body: "Uses tree-sitter AST parsing to map function signatures across large codebases so local 14B–32B models understand cross-file dependencies within a 16K–32K context window." },
      { heading: "Architect + Editor Dual-Model Mode", body: "Pair a reasoning model (like DeepSeek-R1 14B/32B) to plan changes with a fast coder model (Qwen 2.5 Coder) to apply clean search-and-replace blocks." }
    ]
  },
  "lobechat": {
    sectionTitle: "Team & Power-User Scenarios for LobeChat",
    intro: "LobeChat delivers a polished, multi-provider web workspace featuring interactive Artifacts, plugin ecosystems, and visual knowledge bases.",
    cards: [
      { heading: "Live HTML/React Artifacts & Diagrams", body: "Render interactive web previews, Mermaid architecture charts, and SVG graphics side-by-side with model responses—ideal for frontend prototyping." },
      { heading: "Multi-Modal & Plugin Ecosystem", body: "Combine local Ollama endpoints with web search plugins, voice TTS/STT, and vision uploads inside a responsive interface that feels like a commercial SaaS app." },
      { heading: "Self-Hosted Docker Deployment", body: "Deploy with PostgreSQL and pgvector for persistent team knowledge bases, custom agent personas, and role-based access without per-seat subscriptions." }
    ]
  },
  "open-webui": {
    sectionTitle: "Why Self-Hosters Standardize on Open WebUI",
    intro: "Open WebUI is the go-to browser frontend for Ollama and OpenAI-compatible servers, turning a single home GPU into a multi-user ChatGPT workspace.",
    cards: [
      { heading: "Built-In Document RAG & Citations", body: "Drop PDFs, Markdown folders, or web URLs directly into chat to query private documents using local embedding models like nomic-embed-text." },
      { heading: "Multi-User Auth & Model Routing", body: "Create separate accounts for family or engineering teams, enforce model permissions, and compare outputs side-by-side in Arena mode." },
      { heading: "Pipelines & Custom Python Functions", body: "Extend chat with automated web scraping, ComfyUI image triggers, or custom filter scripts without modifying core frontend code." }
    ]
  },
  "comfyui": {
    sectionTitle: "Production Image & Video Pipelines in ComfyUI",
    intro: "ComfyUI replaces rigid sliders with a node-based execution graph, giving creators exact control over FLUX.1, SDXL, and Wan 2.2 video memory management.",
    cards: [
      { heading: "Smart VRAM Offloading on 8GB–12GB Cards", body: "Load GGUF-quantized diffusion models while offloading heavy T5-XXL text encoders to CPU RAM, preventing CUDA Out of Memory crashes on consumer GPUs." },
      { heading: "Reproducible JSON Workflows", body: "Every generated PNG embeds its exact node graph—drag any output image back into the canvas to restore samplers, LoRA weights, and ControlNet wiring." },
      { heading: "Day-Zero Support for New Architectures", body: "New open-weight image and video releases (FLUX.1, Wan 2.2, Hunyuan3D) almost always land as ComfyUI custom nodes weeks before legacy WebUIs." }
    ]
  },
  "automatic1111-stable-diffusion-webui": {
    sectionTitle: "Classic Image Generation Workflows in Automatic1111",
    intro: "Automatic1111 remains a familiar tab-driven studio for SD 1.5 and SDXL artists who prefer direct txt2img/img2img controls and mature inpainting extensions.",
    cards: [
      { heading: "Fast Inpainting & Regional Masking", body: "Paint masks directly over faces, hands, or backgrounds and iterate with ControlNet and ADetailer extensions without wiring complex node graphs." },
      { heading: "Massive Legacy Extension Library", body: "Tap into years of community scripts for XYZ hyperparameter grids, prompt matrix testing, and one-click upscaling." },
      { heading: "VRAM Flags for Older GPUs", body: "Use --medvram or --lowvram launch arguments to keep SDXL generation stable on 6GB–8GB cards where full FP16 checkpoints would otherwise crash." }
    ]
  },
  "vllm": {
    sectionTitle: "High-Throughput Production Serving with vLLM",
    intro: "vLLM is built for concurrency rather than solo desktop chat, using PagedAttention to serve dozens of simultaneous requests on Linux CUDA servers.",
    cards: [
      { heading: "PagedAttention Memory Efficiency", body: "Eliminates KV Cache fragmentation so 24GB–80GB GPUs sustain high batch throughput without wasted memory blocks." },
      { heading: "Continuous Batching for APIs", body: "Dynamically interleaves incoming prompts so short requests finish immediately instead of waiting behind long generation streams." },
      { heading: "AWQ, GPTQ & FP8 TensorRT Speed", body: "Serve quantized enterprise weights over a drop-in OpenAI-compatible REST endpoint for internal apps, agents, and evaluation pipelines." }
    ]
  },
  "llama-cpp": {
    sectionTitle: "Low-Level Inference & Portability with llama.cpp",
    intro: "Written in pure C/C++, llama.cpp is the foundational engine powering Ollama, LM Studio, and Jan—offering unmatched control over quantization and hardware backends.",
    cards: [
      { heading: "Granular GGUF Quantization Control", body: "Run importance-matrix quantizations (IQ4_XS, IQ3_M, Q4_K_M) and split layers precisely with -ngl to squeeze 27B–70B models onto hybrid GPU + CPU RAM rigs." },
      { heading: "Cross-Platform Hardware Backends", body: "Compile with CUDA, Metal, Vulkan, ROCm, or AVX-512 CPU instructions to run LLMs on everything from Raspberry Pis to multi-GPU Linux servers." },
      { heading: "Lightweight llama-server Binary", body: "Deploy a single zero-dependency binary with Flash Attention (-fa) and quantized KV Cache (--cache-type-k q8_0) for minimal RAM overhead." }
    ]
  },
  "anythingllm": {
    sectionTitle: "Turnkey Private Document Chat with AnythingLLM",
    intro: "AnythingLLM packages vector databases, document chunkers, and workspace permissions into a single desktop or Docker app built specifically for private RAG.",
    cards: [
      { heading: "Workspace-Isolated Knowledge Bases", body: "Separate legal contracts, codebase docs, and personal notes into distinct workspaces so retrieval context never bleeds across projects." },
      { heading: "Zero-Config Embedded Vector DB", body: "Ships with LanceDB out of the box—upload PDFs, DOCX, and CSVs without provisioning external Pinecone, Qdrant, or Postgres containers." },
      { heading: "Built-In No-Code Agent Skills", body: "Enable web scraping, SQL querying, and document summarization agents on top of local Ollama or LM Studio models." }
    ]
  },
  "librechat": {
    sectionTitle: "Enterprise-Ready Self-Hosted Chat with LibreChat",
    intro: "LibreChat mirrors the familiar ChatGPT web experience while adding multi-endpoint routing, code interpreters, and granular user governance.",
    cards: [
      { heading: "Unified Multi-Backend Routing", body: "Connect local Ollama/vLLM servers alongside Anthropic, OpenAI, and Groq keys in one interface with per-user token budgets." },
      { heading: "Conversation Forking & Search", body: "Branch complex technical threads at any message, search across thousands of past chats via Meilisearch, and export clean Markdown." },
      { heading: "SSO & Team Governance", body: "Supports OAuth2, LDAP, and OpenID Connect for companies replacing paid ChatGPT Team seats with a private Docker stack." }
    ]
  },
  "n8n": {
    sectionTitle: "Local AI Workflow Automation with n8n",
    intro: "n8n connects local LLMs to 400+ real-world apps, databases, and webhooks via visual node graphs that run completely on your own server.",
    cards: [
      { heading: "Native Ollama & LangChain AI Nodes", body: "Trigger local summarization, structured JSON extraction, and autonomous tool-calling agents whenever a webhook, email, or RSS feed fires." },
      { heading: "Zero Per-Task SaaS Markup", body: "Run high-volume scraping, data enrichment, and Slack/Discord bots on a $5 VPS or home server without Zapier's per-operation billing." },
      { heading: "Custom JavaScript & Python Code Steps", body: "Drop inline code nodes anywhere in a workflow to clean scraped HTML, validate LLM outputs, or call local FastAPI microservices." }
    ]
  },
  "dify": {
    sectionTitle: "Visual LLM App & RAG Studio in Dify",
    intro: "Dify bridges prompt engineering and production deployment, letting teams build, evaluate, and publish local AI chatbots and agent workflows visually.",
    cards: [
      { heading: "Visual Prompt & Workflow Orchestration", body: "Chain conditional branches, HTTP requests, and local Ollama models into reproducible pipelines with step-by-step execution traces." },
      { heading: "Managed RAG Chunking & Retrieval", body: "Inspect exact document chunks, tune hybrid keyword + vector reranking, and test retrieval accuracy before exposing an API." },
      { heading: "One-Click Embeddable Web Apps", body: "Publish internal support bots or form generators as standalone web pages or REST APIs backed by your local GPU server." }
    ]
  }
};

function hashSlug(s: string): number {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return Math.abs(h);
}

export function getToolWorkflowProfile(tool: ToolMetaInput): ToolWorkflowProfile {
  if (CUSTOM_PROFILES[tool.slug]) {
    return CUSTOM_PROFILES[tool.slug];
  }

  const h = hashSlug(tool.slug);
  const cat = (tool.category || "AI").toLowerCase();
  const vram = tool.min_vram_gb ?? 0;
  const ram = tool.min_ram_gb ?? 8;
  const plats = (tool.platforms || []).join(", ") || "Windows, macOS, Linux";
  const lic = tool.license || "Open-Source";
  const alts = (tool.alternatives || []).slice(0, 2).join(" and ");
  const tags = (tool.tags || []).slice(0, 3).join(", ");
  const desc = (tool.short_description || "").trim();

  const titles = [
    `Practical ${tool.name} Deployment & Hardware Notes`,
    `Running ${tool.name} in a Local ${tool.category || "AI"} Stack`,
    `Key Strengths & Setup Profile for ${tool.name}`,
    `Operational Fit: When to Pick ${tool.name}`
  ];

  const intros = [
    desc
      ? `${desc} Below is how ${tool.name} behaves on consumer hardware (${plats}) and where it fits best.`
      : `${tool.name} targets ${tool.category || "local AI"} workflows on ${plats} under ${lic} licensing.`,
    `Before provisioning ${tool.name} on ${plats}, review its memory footprint (${vram > 0 ? `${vram}GB VRAM` : `CPU-only, ${ram}GB RAM`}), offline behavior, and workflow tradeoffs.`,
    `Evaluating ${tool.name} for private ${tool.category || "AI"} tasks comes down to hardware headroom, ${lic} flexibility, and how cleanly it integrates into your existing stack.`
  ];

  let card1: ToolWorkflowCard;
  if (cat.includes("image") || cat.includes("video") || cat.includes("3d")) {
    card1 = {
      heading: `Local Rendering & Asset Control`,
      body: `${tool.name} keeps prompts, reference assets, and generated frames on your own drive (${plats}) without cloud queues, watermark limits, or per-render credits.`
    };
  } else if (cat.includes("audio") || cat.includes("voice") || cat.includes("tts") || cat.includes("speech")) {
    card1 = {
      heading: `Private Audio & Voice Processing`,
      body: `Process recordings, voice clones, or transcripts locally inside ${tool.name} with zero third-party audio retention—ideal for podcasts, meetings, and real-time voice agents.`
    };
  } else if (cat.includes("code") || cat.includes("coding") || cat.includes("dev")) {
    card1 = {
      heading: `Proprietary Codebase Safety`,
      body: `Keep source files, git diffs, and internal APIs off external servers while using ${tool.name} (${lic}) for local completions, refactoring, or repository queries.`
    };
  } else if (cat.includes("ocr") || cat.includes("doc") || cat.includes("rag") || cat.includes("pdf")) {
    card1 = {
      heading: `Air-Gapped Document Extraction`,
      body: `Ingest sensitive PDFs, financial tables, or internal wikis directly on ${plats} using ${tool.name} without uploading confidential files to metered SaaS APIs.`
    };
  } else {
    card1 = {
      heading: tool.runs_offline ? `Offline-First Execution (${lic})` : `Self-Hosted Stack Ownership`,
      body: tool.runs_offline
        ? `${tool.name} operates directly on ${plats}${tool.requires_signup ? " with optional external API hooks" : " without mandatory account walls"}, giving you predictable local latency.`
        : `Host ${tool.name} on your own workstation or LAN server under ${lic} terms to control model routing, logs, and uptime.`
    };
  }

  let card2: ToolWorkflowCard;
  if (vram === 0) {
    card2 = {
      heading: `CPU-Only & Laptop Friendly (${ram}GB RAM)`,
      body: `Requires no discrete NVIDIA GPU—runs on standard x86/ARM CPUs with ${ram}GB+ system memory, making ${tool.name} viable on ultrabooks, MacBooks, and headless VPS nodes.`
    };
  } else if (vram <= 8) {
    card2 = {
      heading: `Entry GPU Footprint (${vram}GB VRAM / ${ram}GB RAM)`,
      body: `Fits comfortably on mainstream 8GB GPUs (RTX 4060 / 5060) and 16GB Apple Silicon Macs, leaving enough memory headroom for OS buffers and background apps.`
    };
  } else if (vram <= 12) {
    card2 = {
      heading: `Mid-Range 12GB GPU Target (${ram}GB RAM)`,
      body: `Needs at least ${vram}GB VRAM (such as an RTX 3060 12GB or RTX 4070) paired with ${ram}GB+ system RAM to avoid slow PCIe offloading during sustained runs.`
    };
  } else {
    card2 = {
      heading: `High-VRAM Workstation Class (${vram}GB+ VRAM)`,
      body: `Designed for 16GB–24GB+ GPUs (RTX 5060 Ti 16GB, RTX 3090, RTX 4090) or 32GB+ Unified Memory Macs to hold full weights and active buffers in fast memory.`
    };
  }

  const card3: ToolWorkflowCard = alts
    ? {
        heading: `Migrating Away from ${alts}`,
        body: `Teams adopt ${tool.name} to replace recurring ${alts} subscriptions with fixed local hardware costs${tags ? `, especially for ${tags} tasks` : ""}.`
      }
    : {
        heading: `Ecosystem & Workflow Fit`,
        body: `Best deployed when you need ${lic} licensing, repeatable local execution on ${plats}${tags ? `, and focused support for ${tags}` : ""}.`
      };

  return {
    sectionTitle: titles[h % titles.length],
    intro: intros[h % intros.length],
    cards: [card1, card2, card3]
  };
}
