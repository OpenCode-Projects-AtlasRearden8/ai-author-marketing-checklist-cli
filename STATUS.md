# Build Status — KDP Author Marketing Checklist CLI

## What Was Built

A local-first Python CLI (`kdp-marketing`) for KDP authors who handle their own book promotion. Built for
authors doing their own marketing who previously relied on spreadsheets or memory — steps kept getting missed,
or they paid marketing pros hundreds to thousands of dollars.

### Core features

1. **Four KDP-specific marketing checklists** (all with deadlines relative to launch day):
   - **Launch Timeline** (10 items): KDP Select enrollment, Author Central setup, cover/interior design,
     manuscript upload, pre-order setup, ARC distribution, launch day publishing, BookBub submission,
     ARC thank-you follow-up, AMS ads
   - **Promotional Activities** (6 items): Free day promotion, countdown deal, social media announcement
     sequence, guest blog/interview, email newsletter blast, Goodreads giveaway
   - **Social Media Scheduling** (5 items): Twitter/X launch thread, Instagram cover reveal, Facebook event,
     LinkedIn post, Pinterest mood board
   - **AI-Assisted Ad Copy** (4 items): Amazon copy, Facebook copy, BookBub copy generation, human review

2. **Output formats**: Markdown (human-readable tables) and JSON (machine-readable for scripts/CI/CD)

3. **AI-assisted ad copy generation**: Uses local OpenAI-compatible endpoint (defaults to Ollama at
   localhost:11434/v1). Falls back to template-based copy when LLM unavailable. Generates variants for
   Amazon (headline+description), Facebook (primary text+headline+CTA), BookBub (hook+3 bullets).

4. **Zero API keys required**: Works out of the box with local Ollama. Configurable via environment
   variables or CLI flags (KDP_LLM_BASE_URL, KDP_LLM_MODEL, KDP_LLM_API_KEY, etc.)

5. **Tests**: 25 pytest tests covering checklists, output formatting, and ad copy generation

6. **No secrets or personal data**: No API keys, tokens, or personal information stored in files

### Project structure

```
ai-author-marketing-checklist-cli/
├── LICENSE
├── README.md
├── idea.md
├── pyproject.toml
├── STATUS.md
├── kdp_marketing/
│   ├── __init__.py        # Package init, exports main
│   ├── __main__.py        # python -m kdp_marketing support
│   ├── cli.py             # CLI entry point (argparse subcommands)
│   ├── checklists.py      # 4 checklist definitions with ChecklistItem dataclass
│   ├── config.py          # LLM endpoint configuration via env vars
│   ├── copy.py            # AI ad copy generation (LLM + fallback templates)
│   └── output.py          # Markdown/JSON export helpers
└── tests/
    ├── test_checklists.py
    └── test_copy.py
```

## How to Run

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install package
pip install -e .

# Run tests
pytest -v

# List available checklists
kdp-marketing list

# Show a checklist as Markdown
kdp-marketing show launch

# Export checklist as JSON
kdp-marketing export promo --format json --output promo.json

# Generate AI ad copy for Amazon
kdp-marketing generate-copy amazon --product-name "My Book"

# Generate ad copy for all platforms
kdp-marketing generate-all-copy --product-name "My Book" --output ad-copy.json

# Run as a module
python -m kdp_marketing list
```

## Verification Results

- ✅ All 25 pytest tests pass
- ✅ CLI commands verified: `list`, `show`, `export`, `generate-copy`, `generate-all-copy`
- ✅ Markdown and JSON output verified working
- ✅ Fallback ad copy generation works without LLM (all 3 platforms)
- ✅ `python -m kdp_marketing` works
- ✅ Package installs cleanly with `pip install -e .`
- ✅ LICENSE contains exact copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- ✅ README credits Asdale Dynamics, LLC
- ✅ No API keys, secrets, or personal data in files
- ✅ No `.github/workflows` files
- ✅ Git initialized and committed locally (no remotes)

## Known Gaps

1. **BookBub fallback now works** — previously returned "Could not generate copy." Fixed with proper
   BookBub template variants (hook + 3 bullets).

2. **CLI coverage low** — cli.py at ~13% test coverage. No tests for individual CLI commands yet.
   Could add tests using `CliRunner` or subprocess mocking.

3. **`__main__.py` coverage 0%** — trivial entry point, not exercised by tests.

4. **No persistence** — checklist completion status (`mark_complete`) is in-memory only. Could add a
   `--mark` flag with local JSON state file for tracking progress across sessions.

5. **Basic LLM prompts** — ad copy generation prompts are straightforward without few-shot examples.
   Could be enhanced for better copy quality.

6. **No internationalization** — all copy and UI in English only.

## License & Credit

- MIT License with `Copyright (c) 2026 Asdale Dynamics, LLC`
- Asdale Dynamics, LLC credited in README.md and LICENSE
- Dylan Asdale, registered nurse turned AI author, founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026)