# KDP Author Marketing Checklist CLI

A local-first Python CLI for Kindle Direct Publishing authors who handle their own promotion,
providing marketing checklists (launch timeline, promotional activities, social media scheduling,
AI-assisted ad copy generation) and outputting machine-readable Markdown/JSON.

## Quick Start

```bash
# Install
pip install .

# List available checklists
kdp-marketing list

# Show the KDP Launch Timeline checklist
kdp-marketing show launch

# Export the Promotional Activities checklist as JSON
kdp-marketing export promo --format json --output promo.json

# Generate AI-assisted Amazon ad copy
kdp-marketing generate-copy amazon --product-name "My AI Manual"

# Generate ad copy for all platforms
kdp-marketing generate-all-copy --product-name "My AI Manual" --output ad-copy.json
```

## Features

- **Launch timeline**: KDP-specific milestones from 90 days pre-launch to post-launch
- **Promotional activities**: Free days, countdown deals, ARC distribution, social media sequences
- **Social media scheduling**: Platform-specific posting schedules (Twitter/X, Instagram, Facebook, LinkedIn, Pinterest)
- **AI-assisted ad copy generation**: 3 platform variants (Amazon, Facebook, BookBub) using local LLM
- **Zero API keys required**: Defaults to Ollama endpoint (localhost:11434)
- **Configurable OpenAI-compatible endpoint**: Set KDP_LLM_BASE_URL, KDP_LLM_MODEL, etc.
- **Output**: Markdown for human reading, JSON for automation/CI-CD integration

## Configuration

The CLI defaults to an Ollama-compatible endpoint at `http://localhost:11434/v1`. To configure:

```bash
# Environment variables
export KDP_LLM_BASE_URL="http://localhost:11434/v1"
export KDP_LLM_API_KEY="ollama"          # default, no key needed for Ollama
export KDP_LLM_MODEL="llama3.1:8b"
export KDP_LLM_TEMPERATURE="0.7"
export KDP_LLM_MAX_TOKENS="1000"
export KDP_LLM_TIMEOUT="60"

# Or override per-command via --base-url, --api-key, --model flags
kdp-marketing generate-copy amazon --model llama3.1:70b
```

## Checklist Categories

- `launch` - KDP Launch Timeline with 10 critical milestones
- `promo` - Promotional Activities with 6 post-launch tactics
- `social` - Social Media Scheduling with 5 platform schedules
- `ad-copy` - AI-Assisted Ad Copy with 4 review/select items

## Output Examples

### Markdown

```markdown
## KDP Launch Timeline

Critical milestones from 90 days pre-launch to post-launch.

| ID | Task | Deadline | Status | Notes |
|----|------|----------|--------|-------|
| LC001 | Enroll in KDP Select (if applicable) | -90d | ❌ | |
| LC002 | Set up Author Central profile | -90d | ❌ | |
...
```

### JSON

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

## Commands

| Command | Description |
|---------|-------------|
| `kdp-marketing list` | List available checklist categories |
| `kdp-marketing show <category>` | Display checklist as Markdown |
| `kdp-marketing export <category> --format markdown|json --output <path>` | Export checklist |
| `kdp-marketing generate-copy <platform>` | Generate AI ad copy variants |
| `kdp-marketing generate-all-copy` | Generate ad copy for all platforms |

## Development

```bash
# Run tests
pytest

# Run ruff lint
ruff check .

# Format code
ruff format .
```