"""Command-line interface for KDP Author Marketing Checklist."""

from __future__ import annotations

import argparse
import json
import sys

from .checklists import list_checklists, get_checklist
from .output import export_markdown, export_json, save_markdown, save_json
from .copy import generate_ad_copy, generate_all_ad_copy, save_ad_copy
from .config import DEFAULT_CONFIG

APP_NAME = "kdp-marketing"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="KDP Author Marketing Checklist CLI - local-first marketing tools for self-published authors.",
    )
    subparsers = parser.add_subparsers(dest="command")

    # list command
    subparsers.add_parser("list", help="List available checklist categories.")

    # show command
    show_parser = subparsers.add_parser("show", help="Display a checklist as Markdown.")
    show_parser.add_argument("category", choices=list_checklists(), help="Checklist category.")
    show_parser.add_argument("--output", "-o", help="Output file path.")

    # export command
    export_parser = subparsers.add_parser("export", help="Export checklist as Markdown or JSON.")
    export_parser.add_argument("category", choices=list_checklists(), help="Checklist category.")
    export_parser.add_argument("--format", "-f", choices=["markdown", "json"], default="markdown", help="Output format.")
    export_parser.add_argument("--output", "-o", required=True, help="Output file path.")

    # generate-copy command
    copy_parser = subparsers.add_parser("generate-copy", help="Generate AI-assisted ad copy variants.")
    copy_parser.add_argument("platform", choices=["amazon", "facebook", "bookbub"], help="Ad platform.")
    copy_parser.add_argument("--product-name", default="Your Book", help="Name of your book/product.")
    copy_parser.add_argument("--prompt-hint", default="", help="Additional hint for copy generation.")
    copy_parser.add_argument("--output", "-o", help="Save copy to JSON file.")
    copy_parser.add_argument(
        "--base-url", default=DEFAULT_CONFIG.llm.base_url, help="LLM endpoint base URL."
    )
    copy_parser.add_argument(
        "--api-key", default=DEFAULT_CONFIG.llm.api_key, help="LLM API key (default uses Ollama no-auth)."
    )
    copy_parser.add_argument("--model", default=DEFAULT_CONFIG.llm.model, help="LLM model name.")

    # generate-all-copy command
    all_copy_parser = subparsers.add_parser("generate-all-copy", help="Generate ad copy for all platforms.")
    all_copy_parser.add_argument("--product-name", default="Your Book", help="Name of your book/product.")
    all_copy_parser.add_argument("--output", "-o", help="Save copy to JSON file.")
    all_copy_parser.add_argument(
        "--base-url", default=DEFAULT_CONFIG.llm.base_url, help="LLM endpoint base URL."
    )
    all_copy_parser.add_argument(
        "--api-key", default=DEFAULT_CONFIG.llm.api_key, help="LLM API key (default uses Ollama no-auth)."
    )
    all_copy_parser.add_argument("--model", default=DEFAULT_CONFIG.llm.model, help="LLM model name.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 1

    if args.command == "list":
        print("Available checklist categories:")
        for cat in list_checklists():
            print(f"  - {cat}")
        return 0

    if args.command == "show":
        checklist = get_checklist(args.category)
        md = export_markdown(checklist)
        if args.output:
            save_markdown(checklist, args.output)
            print(f"Saved Markdown to {args.output}")
        else:
            print(md)
        return 0

    if args.command == "export":
        checklist = get_checklist(args.category)
        if args.format == "markdown":
            save_markdown(checklist, args.output)
        else:
            save_json(checklist, args.output)
        print(f"Exported {args.category} checklist to {args.output}")
        return 0

    if args.command == "generate-copy":
        config = DEFAULT_CONFIG
        if args.base_url != DEFAULT_CONFIG.llm.base_url:
            from .config import LLMConfig, AppConfig  # noqa: F401
            config = DEFAULT_CONFIG
            config.llm.base_url = args.base_url
            config.llm.api_key = args.api_key
            config.llm.model = args.model
        copy_text = generate_ad_copy(args.platform, args.product_name, args.prompt_hint, config)
        if args.output:
            save_ad_copy({args.platform: copy_text}, args.output)
            print(f"Saved ad copy to {args.output}")
        else:
            print(copy_text)
        return 0

    if args.command == "generate-all-copy":
        config = DEFAULT_CONFIG
        if args.base_url != DEFAULT_CONFIG.llm.base_url:
            config.llm.base_url = args.base_url
            config.llm.api_key = args.api_key
            config.llm.model = args.model
        copy_data = generate_all_ad_copy(args.product_name, config)
        if args.output:
            save_ad_copy(copy_data, args.output)
            print(f"Saved all ad copy to {args.output}")
        else:
            print(json.dumps(copy_data, indent=2))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())