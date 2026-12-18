# KDP Author Marketing Checklist CLI

A friendly, local-first Python CLI for Kindle Direct Publishing authors who handle their own book promotion.
Built by Asdale Dynamics, LLC — Dylan Asdale's Indiana-based company focused on beginner-friendly AI education,
books, and practical tools you can use or sell yourself.

## Who this is for

You wrote a book. You're publishing it on KDP. You're doing your own marketing because hiring a pro costs
hundreds or thousands of dollars. Maybe you're using a spreadsheet or just trying to remember everything —
and steps keep slipping through the cracks (like forgetting to schedule a BookBub promo 30 days out, or missing
the KDP Select enrollment window).

This tool gives you a clear, step-by-step checklist so nothing gets missed. It works locally — no API keys,
no accounts, no subscriptions. Just run it and go.

## Quick Start

```bash
# Install
pip install .

# See what checklists are available
kdp-marketing list

# Show the KDP Launch Timeline checklist (90 days pre-launch to post-launch)
kdp-marketing show launch

# Export the Promotional Activities checklist as JSON
kdp-marketing export promo --format json --output promo.json

# Generate AI-assisted Amazon ad copy variants
kdp-marketing generate-copy amazon --product-name "My Book"

# Generate ad copy for Amazon, Facebook, and BookBub all at once
kdp-marketing generate-all-copy --product-name "My Book" --output ad-copy.json
```

## What you get

| Category | What's included | Items |
|----------|-----------------|-------|
| `launch` | KDP Launch Timeline — from KDP Select enrollment to launch day and beyond | 10 items |
| `promo` | Promotional Activities — free days, countdown deals, ARC distribution, newsletters | 6 items |
| `social` | Social Media Scheduling — Twitter/X, Instagram, Facebook, LinkedIn, Pinterest | 5 items |
| `ad-copy` | AI-Assisted Ad Copy — generate variants for Amazon, Facebook, BookBub | 4 items |

## Output formats

**Markdown** — human-readable tables you can print or share:

```markdown
## KDP Launch Timeline

Critical milestones from 90 days pre-launch to post-launch.

| ID | Task | Deadline | Status | Notes |
|----|------|----------|--------|-------|
| LC001 | Enroll in KDP Select (if applicable) | -90d | ❌ | |
| LC002 | Set up Author Central profile | -90d | ❌ | |
...
```

**JSON** — machine-readable for scripts or other tools:

```json
{
  "name": "KDP Launch Timeline",
  "category": "launch",
  "description": "Critical milestones from 90 days pre-launch to post-launch.",
  "items": [
    {
      "id": "LC001",
      "title": "Enroll in KDP Select (if applicable)",
      "description": "Decide whether to enroll in KDP Select for Kindle Unlimited benefits.",
      "deadline_days": -90,
      "completed": false,
      "notes": ""
    },
    ...
  ]
}
```

## AI-assisted ad copy

The CLI can generate ad copy variants for three platforms using a local LLM:

- **Amazon** — headline + description variants (3 variants)
- **Facebook** — primary text, headline, CTA variants (4 variants)
- **BookBub** — hook + benefit bullets variants (3 variants)

By default, it connects to Ollama running on `http://localhost:11434/v1`. No API key needed — Ollama runs
completely on your machine.

If Ollama isn't available, the CLI falls back to built-in template copy so you always get something to work with.

### Configuration

You can set these environment variables (or use CLI flags):

```bash
# Default values — no changes needed if you're using Ollama locally
export KDP_LLM_BASE_URL="http://localhost:11434/v1"
export KDP_LLM_API_KEY="ollama"
export KDP_LLM_MODEL="llama3.1:8b"
export KDP_LLM_TEMPERATURE="0.7"
export KDP_LLM_MAX_TOKENS="1000"
export KDP_LLM_TIMEOUT="60"
```

Override per-command:

```bash
kdp-marketing generate-copy amazon --product-name "My Book" --model llama3.1:70b
kdp-marketing generate-all-copy --product-name "My Book" --base-url http://localhost:11434/v1
```

## Commands at a glance

| Command | What it does |
|---------|-------------|
| `kdp-marketing list` | List available checklist categories |
| `kdp-marketing show <category>` | Display a checklist as Markdown |
| `kdp-marketing export <category> --format markdown\|json --output <path>` | Save a checklist to a file |
| `kdp-marketing generate-copy <platform>` | Generate AI ad copy variants for one platform |
| `kdp-marketing generate-all-copy` | Generate ad copy for all three platforms |

You can also run as a module:

```bash
python -m kdp_marketing list
```

## Development

```bash
# Run tests
pytest

# Lint
ruff check .
```

## License & Credit

This project is licensed under the MIT License.

Copyright (c) 2026 Asdale Dynamics, LLC

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical tools.
Learn more at dylanasdale.github.io