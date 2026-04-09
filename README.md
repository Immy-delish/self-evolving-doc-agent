# Self-Evolving Document Agent

A brand-aware document generation system that **improves its own skill instructions** after every run — inspired by Andrej Karpathy's auto-research project.

---

## What It Does

1. **Generates** polished pptx / docx / xlsx documents from a plain English request
2. **Applies** your brand rules (colors, fonts, tone) to every document automatically
3. **Critiques** its own output after each run
4. **Rewrites** its skill instructions to do better next time
5. **Gets smarter** without you changing any code

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Get an OpenRouter API key

- Go to https://openrouter.ai
- Sign up (free tier available)
- Copy your API key

### 3. Set your API key

```bash
export OPENROUTER_API_KEY=your_key_here
```

### 4. (Optional) Set your brand

Edit `brand_config.json` with your company's colors, fonts, name, and tone.

---

## Running

### Interactive mode (recommended)
```bash
python main.py
```

### Single command
```bash
python main.py "Create a pitch deck for our Series A fundraise"
python main.py "Write a project proposal for a mobile app" --type docx
python main.py "Build a Q4 budget tracker with revenue and expenses" --type xlsx
```

### Skip the self-improvement loop
```bash
python main.py "Make slides for our team meeting" --no-improve
```

---

## How Self-Improvement Works

After every document is generated:

```
User Request
    ↓
Read skill instructions (skills/pptx_skill.md etc.)
    ↓
Generate document content via LLM
    ↓
Build actual file (pptx / docx / xlsx)
    ↓
LLM critiques: "What rule was missing? What was unclear?"
    ↓
Append new rules to skill file
    ↓
Next run uses the improved instructions ← loop
```

The skill files in `skills/` grow and improve over time. You can read them at any time with:
```bash
# In interactive mode:
> skills
```

---

## Project Structure

```
doc_agent/
├── main.py               ← Entry point (run this)
├── orchestrator.py       ← Main pipeline
├── brand_brain.py        ← Brand config loader
├── skill_manager.py      ← Reads/writes skill files
├── document_generator.py ← LLM content generation
├── llm_client.py         ← OpenRouter API client
├── self_improver.py      ← Critique + improvement loop
├── brand_config.json     ← Your brand settings
├── requirements.txt
├── skills/
│   ├── pptx_skill.md     ← PPTX instructions (evolves)
│   ├── docx_skill.md     ← DOCX instructions (evolves)
│   └── xlsx_skill.md     ← XLSX instructions (evolves)
├── tools/
│   ├── pptx_tool.py      ← PowerPoint builder
│   ├── docx_tool.py      ← Word doc builder
│   └── xlsx_tool.py      ← Excel builder
└── output/               ← Generated files go here
```

---

## Changing the AI Model

By default uses `anthropic/claude-sonnet-4-5` via OpenRouter.
To change:

```bash
export LLM_MODEL=openai/gpt-4o
# or
export LLM_MODEL=google/gemini-pro
```

See all available models at https://openrouter.ai/models
