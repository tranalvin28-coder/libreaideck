// Hand-written content for /alternatives/ pages that got Search Console impressions while noindexed (Dec 24, 2026).
// Written per page from the queries people used (e.g. "multion alternative", "topaz photo alternative free").
// When a slug has an entry here, it replaces the generic category block and adds its FAQs first.
export interface AltHandwritten {
  title: string;
  description: string;
  lead: string;
  sections: Array<{ h2: string; paras: string[] }>;
  faqs: Array<{ q: string; a: string }>;
}

export const ALT_HANDWRITTEN: Record<string, AltHandwritten> = {
  "topaz-photo-ai": {
    title: "Free Topaz Photo AI Alternatives: Real-ESRGAN & Upscayl",
    description: "Free, offline Topaz Photo AI alternatives: Upscayl (desktop app) and Real-ESRGAN for upscaling, plus what they don't replace (denoise, face recovery).",
    lead: "Topaz Photo AI bundles upscaling, denoising, sharpening and face recovery in one paid desktop app. The free tools below cover the part most people use it for, upscaling, and run entirely on your own computer.",
    sections: [
      { h2: "Which free tool to pick", paras: [
        "Upscayl is the closest experience to Topaz: a desktop app for Windows, macOS and Linux where you drop in a photo, pick a model and get a 2x to 4x upscale. It uses Real-ESRGAN-family models under the hood and needs a GPU with Vulkan support; it is free and open source (AGPL-3.0).",
        "Real-ESRGAN is the underlying model family. Use it directly from the command line or inside ComfyUI when you want batch processing, scripting, or to pick specific models such as the anime-tuned variants."
      ]},
      { h2: "What these tools do not replace", paras: [
        "Topaz's denoise and sharpen-on-blur features have no single free equivalent in one app. For faces, open-source face restoration models such as GFPGAN or CodeFormer (often used through ComfyUI) fill the gap; for noise, a light denoise in your photo editor before upscaling usually works better than upscaling a noisy image.",
        "Upscaled output can invent fine detail that was never in the photo. That is fine for prints and wallpapers, but not for documents or evidence where accuracy matters."
      ]},
      { h2: "Hardware you need", paras: [
        "Both run on mid-range GPUs; a card with 4 GB of VRAM handles typical photo upscales, and more VRAM mainly lets you process larger images in one tile. Without a GPU, Real-ESRGAN still runs on a CPU but is much slower."
      ]}
    ],
    faqs: [
      { q: "Is there a free alternative to Topaz Photo AI?", a: "Yes for upscaling: Upscayl (a free desktop app) and Real-ESRGAN (the model it is built on). Denoise and face recovery need separate free tools such as GFPGAN or CodeFormer." },
      { q: "Is Upscayl as good as Topaz?", a: "For straightforward 2x–4x upscales it is close for many photos. Topaz is stronger as an all-in-one editor that also denoises and sharpens automatically." },
      { q: "Does Upscayl work offline?", a: "Yes. Once installed, it processes images locally and does not upload them." }
    ]
  },
  "resemble-ai": {
    title: "Free Resemble AI Alternatives: Local Voice Cloning & TTS",
    description: "Free, local Resemble AI alternatives for voice cloning and text-to-speech: GPT-SoVITS and F5-TTS, with license notes and the hardware you need.",
    lead: "Resemble AI is a paid cloud service for voice cloning and text-to-speech. If you want to clone a voice or generate speech without uploading audio, these open-source models run on your own GPU.",
    sections: [
      { h2: "GPT-SoVITS vs. F5-TTS", paras: [
        "GPT-SoVITS clones a voice from a short sample and can be fine-tuned on a few minutes of audio for a closer match. It comes with a web UI, is MIT-licensed, and is popular for Chinese, English and Japanese voices.",
        "F5-TTS does zero-shot cloning from a few seconds of reference audio with natural-sounding prosody. Its code is MIT-licensed, but the released pretrained models are under a non-commercial license because of their training data, so check the license before using it in a paid product."
      ]},
      { h2: "Consent and use", paras: [
        "Only clone voices you have permission to use. Commercial voice services add consent checks and watermarking; with local tools that responsibility is yours."
      ]},
      { h2: "Hardware you need", paras: [
        "Both run on a consumer NVIDIA GPU; a card with 6–8 GB of VRAM is comfortable for inference, and fine-tuning GPT-SoVITS benefits from more. CPU-only generation works but is slow."
      ]}
    ],
    faqs: [
      { q: "What is a free alternative to Resemble AI?", a: "GPT-SoVITS and F5-TTS are free, open-source voice cloning and TTS models that run locally on your GPU." },
      { q: "Can I use F5-TTS commercially?", a: "The code is MIT-licensed, but the official pretrained models are released for non-commercial use. GPT-SoVITS is MIT-licensed." },
      { q: "How much audio do I need to clone a voice?", a: "A few seconds for a zero-shot clone with F5-TTS or GPT-SoVITS; a few minutes of clean audio if you fine-tune GPT-SoVITS for a closer match." }
    ]
  },
  "openai-whisper-api": {
    title: "Free OpenAI Whisper API Alternatives: whisper.cpp & WhisperX",
    description: "Run Whisper yourself instead of paying per minute: whisper.cpp for CPUs and Macs, WhisperX for fast GPU transcription with word timestamps and speakers.",
    lead: "The OpenAI Whisper API charges per minute of audio. The Whisper model itself is open source (MIT), so you can run the same family of models on your own computer for free.",
    sections: [
      { h2: "whisper.cpp vs. WhisperX", paras: [
        "whisper.cpp is a C/C++ port that runs Whisper efficiently on CPUs and Apple Silicon, with no Python setup. It is the easiest option on a laptop or a Mac and works fully offline.",
        "WhisperX runs Whisper on an NVIDIA GPU with batched inference, adds accurate word-level timestamps, and can label speakers (diarization). Speaker labels use a separate pyannote model that requires accepting its terms on Hugging Face."
      ]},
      { h2: "Choosing a model size", paras: [
        "Smaller Whisper models (tiny, base, small) run in real time on almost any machine but make more mistakes. large-v3 and its faster turbo variant give the best accuracy and want a GPU or a recent Mac for reasonable speed."
      ]}
    ],
    faqs: [
      { q: "Is there a free alternative to the OpenAI Whisper API?", a: "Yes. Whisper's model weights are open source, so whisper.cpp or WhisperX can run them locally at no per-minute cost." },
      { q: "Can Whisper run without a GPU?", a: "Yes. whisper.cpp runs on CPUs and Apple Silicon; smaller models are fast enough for real-time use." },
      { q: "Which local option identifies different speakers?", a: "WhisperX, which adds speaker diarization through a pyannote model." }
    ]
  },
  "claude-computer-use": {
    title: "Open-Source Claude Computer Use Alternative: Browser-use",
    description: "Browser-use is a free, open-source alternative to Claude Computer Use for browser tasks. It still needs an LLM: a cloud API or a local model via Ollama.",
    lead: "Claude Computer Use is an Anthropic API feature that lets Claude operate a desktop by looking at screenshots and sending clicks and keystrokes, billed per token. Browser-use is an open-source Python library that does the browser part of that job with the model of your choice.",
    sections: [
      { h2: "How browser-use differs", paras: [
        "Claude Computer Use can control a whole desktop; browser-use controls a web browser only, through Playwright. For web tasks such as filling forms, extracting data or clicking through a site, that is usually what you need, and it is more reliable because it can read the page structure instead of relying on screenshots alone.",
        "Browser-use is free and MIT-licensed, but it is not a model. You connect it to an LLM: a cloud API (including Claude) or a local model served by Ollama if you want everything to stay on your machine."
      ]},
      { h2: "Running it fully local", paras: [
        "Small local models struggle with multi-step web tasks. Expect useful results from capable models in the 30B class or larger, which means a GPU with 24 GB of VRAM or a Mac with plenty of unified memory; smaller models work for short, simple tasks."
      ]}
    ],
    faqs: [
      { q: "Is there an open-source alternative to Claude Computer Use?", a: "For browser tasks, browser-use is the most popular open-source option. It needs an LLM to drive it, which can be local or a cloud API." },
      { q: "Can browser-use control my whole desktop like Claude Computer Use?", a: "No. It automates a web browser. Desktop control needs other tools." },
      { q: "Does browser-use work offline?", a: "Only if you pair it with a local model through Ollama; the library itself runs locally either way." }
    ]
  },
  "multion": {
    title: "Open-Source MultiOn Alternative: Browser-use (Self-Hosted)",
    description: "Self-host your own browser agent instead of MultiOn: browser-use is free and open source and works with cloud APIs or local models via Ollama.",
    lead: "MultiOn is a hosted AI agent that browses the web and completes tasks for you through its app and API. Browser-use gives you the same kind of agent as an open-source library you run yourself.",
    sections: [
      { h2: "What you get with browser-use", paras: [
        "Browser-use drives a real browser through Playwright: it reads the page, decides what to click or type, and repeats until the task is done. You write the task in plain language from Python, and you can watch the browser or run it headless.",
        "Because it runs on your machine, logins, cookies and page data stay with you, and there is no per-task fee beyond what your chosen model costs."
      ]},
      { h2: "What you give up", paras: [
        "A hosted agent handles the infrastructure, retries and scaling. With browser-use you manage the Python environment, the browser, and the model, and you need a capable LLM for multi-step tasks: a cloud API, or a large local model on a 24 GB GPU or a high-memory Mac."
      ]}
    ],
    faqs: [
      { q: "What is a free alternative to MultiOn?", a: "Browser-use, an open-source Python library for building browser agents that you run yourself." },
      { q: "Does browser-use need an API key?", a: "Only if you use a cloud model. With a local model served by Ollama, no API key is needed." },
      { q: "Is browser-use good for scraping and form filling?", a: "Yes, those are its most common uses, especially on sites without an API." }
    ]
  },
  "openai-operator": {
    title: "Open-Source OpenAI Operator Alternative: Browser-use",
    description: "Want an Operator-style browsing agent you control? Browser-use is free and open source and runs with a cloud API or a local model via Ollama.",
    lead: "OpenAI Operator was OpenAI's web-browsing agent, first released as a research preview for ChatGPT Pro users and later folded into ChatGPT's agent mode. Browser-use is an open-source library for building the same kind of browsing agent on your own machine.",
    sections: [
      { h2: "Why people look for an alternative", paras: [
        "Operator-style agents run in OpenAI's cloud browser, need a paid ChatGPT plan, and send the pages you visit through OpenAI. Browser-use runs the browser locally, so you choose the model and where your data goes.",
        "Browser-use is a developer library rather than a chat app: you describe the task in Python and it controls the browser through Playwright."
      ]},
      { h2: "Model choice matters", paras: [
        "Agent quality depends on the model. Cloud models give the most reliable multi-step results; fully local setups through Ollama work best with large models on a 24 GB GPU or a high-memory Mac."
      ]}
    ],
    faqs: [
      { q: "Is there an open-source alternative to OpenAI Operator?", a: "Yes. Browser-use is a free, open-source library for building browser agents that you run yourself." },
      { q: "Is OpenAI Operator still available?", a: "OpenAI moved Operator's browsing ability into ChatGPT's agent mode for paid plans." },
      { q: "Can browser-use run without paying for an API?", a: "Yes, with a local model through Ollama, though large models give much better results on multi-step tasks." }
    ]
  }
};
