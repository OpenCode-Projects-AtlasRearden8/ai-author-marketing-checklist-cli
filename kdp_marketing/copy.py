"""AI-assisted ad copy generation using local OpenAI-compatible endpoint (default Ollama)."""

from __future__ import annotations

import json
from typing import Dict, Any

from .config import DEFAULT_CONFIG


def _call_llm(prompt: str, config: Any = DEFAULT_CONFIG) -> str:
    """Call the OpenAI-compatible LLM endpoint."""
    import urllib.request
    import urllib.error

    url = f"{config.llm.base_url}/chat/completions"
    payload = {
        "model": config.llm.model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": config.llm.temperature,
        "max_tokens": config.llm.max_tokens,
    }
    payload_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload_bytes,
        headers={"Content-Type": "application/json"},
    )
    if config.llm.api_key:
        req.add_header("Authorization", f"Bearer {config.llm.api_key}")

    try:
        with urllib.request.urlopen(req, timeout=config.llm.timeout) as resp:
            data = resp.read().decode("utf-8")
            result = json.loads(data)
            return result.get("choices", [{}])[0].get("message", {}).get("content", "")
    except urllib.error.URLError:
        return _fallback_copy(prompt)


def _fallback_copy(prompt: str) -> str:
    """Generate copy using templates when LLM is unavailable."""
    prompt_lower = prompt.lower()

    if "amazon" in prompt_lower:
        return (
            "AMAZON AD COPY VARIANT 1:\n"
            " headline: \"A New Way to Master AI\"\n"
            " description: \"Learn AI tools, agents, and automation step-by-step. No coding required. Start today.\"\n\n"
            "AMAZON AD COPY VARIANT 2:\n"
            " headline: \"AI Made Simple for Authors\"\n"
            " description: \"From prompts to agents/MCP - your plain English guide to local AI and automation.\"\n\n"
            "AMAZON AD COPY VARIANT 3:\n"
            " headline: \"Free AI Coding Guide\"\n"
            ' description: "Beginner-friendly AI tools and templates for authors. No API keys needed."'
        )
    if "facebook" in prompt_lower:
        return (
            "FACEBOOK AD COPY VARIANT 1:\n"
            ' primary text: "Struggling with AI? You\'re not alone. This manual breaks down AI into plain English steps anyone can follow. Get your copy today!"\n'
            " headline: \"AI Made Simple\"\n"
            " CTA: \"Learn More\"\n\n"
            "FACEBOOK AD COPY VARIANT 2:\n"
            ' primary text: "From ChatGPT to local LLMs - discover the AI tools you actually need. No subscription required. Check out The Massive AI Manual."\n'
            " headline: \"Local AI for Authors\"\n"
            " CTA: \"Shop Now\"\n\n"
            "FACEBOOK AD COPY VARIANT 3:\n"
            ' primary text: "Free AI coding guide for authors - learn prompts, agents, and automation without writing code. Perfect for KDP publishers."\n'
            " headline: \"Free AI for Authors\"\n"
            " CTA: \"Learn More\"\n\n"
            "FACEBOOK AD COPY VARIANT 4:\n"
            ' primary text: "From AI novice to confident user: your step-by-step guide to local AI, agents/MCP, and free coding tools."\n'
            " headline: \"AI for Everyone\"\n"
            " CTA: \"Learn More\""
        )
    if "bookbub" in prompt_lower:
        return (
            "BOOKBUB AD COPY VARIANT 1:\n"
            ' hook: "Tired of overhyped AI books? This one actually delivers step-by-step guidance."\n'
            " bullets: [\"No API keys required - works with local LLMs like Ollama\", \"Beginner-friendly, written by a nurse turned AI author\", \"Practical tools you can use today - from prompts to agents/MCP\"]\n\n"
            "BOOKBUB AD COPY VARIANT 2:\n"
            ' hook: "The AI manual written like a friend: plain English, step by step."\n'
            " bullets: [\"Beginner AI education without the jargon\", \"Practical templates for prompts and agents\", \"Perfect for KDP authors launching their first book\"]\n\n"
            "BOOKBUB AD COPY VARIANT 3:\n"
            ' hook: "Want AI without the monthly subscription? This guide works with local LLMs (Ollama) and requires no API keys."\n'
            " bullets: [\"Free coding tools and prompt templates included\", \"Step-by-step local AI setup\", \"Ideal for authors on a budget\"]"
        )

    return "Could not generate copy."


def generate_ad_copy(
    platform: str,
    product_name: str = "Your Book",
    prompt_hint: str = "",
    config: Any = DEFAULT_CONFIG,
) -> str:
    """Generate platform-specific ad copy variants using LLM or fallback templates."""
    platform_lower = platform.lower().strip()

    if platform_lower == "amazon":
        prompt = (
            f'Generate 3 Amazon Marketing Services ad copy variants for "{product_name}". Each variant should have:\n'
            "- 1 headline (max 40 characters)\n"
            "- 1 description (max 200 characters)\n\n"
            "Focus on: beginner-friendly AI tools, no API keys required, local LLMs like Ollama, step-by-step guides.\n\n"
            'Format as: "HEADLINE: [text]" then "DESCRIPTION: [text]" for each of 3 variants.\n'
            f"Add a hint: {prompt_hint}"
        )
    elif platform_lower == "facebook":
        prompt = (
            f'Generate 4 Facebook ad copy variants for "{product_name}". Each variant should have:\n'
            "- primary text (max 125 characters)\n"
            "- headline (max 40 characters)  \n"
            "- CTA button text\n\n"
            "Focus on: beginner-friendly AI, local LLMs, no API keys, practical for authors.\n\n"
            'Format as: "PRIMARY TEXT: [text]" then "HEADLINE: [text]" then "CTA: [text]" for each of 4 variants.\n'
            f"Add a hint: {prompt_hint}"
        )
    elif platform_lower == "bookbub":
        prompt = (
            f'Generate 3 BookBub ad copy variants for "{product_name}". Each variant should have:\n'
            "- hook (max 80 characters)\n"
            "- 3 benefit bullets (max 40 characters each)\n\n"
            "Focus on: no API keys required, local-first, beginner-friendly, KDP author focused.\n\n"
            'Format as: "HOOK: [text]" then "BULLET 1: [text]" then "BULLET 2: [text]" then "BULLET 3: [text]" for each of 3 variants.\n'
            f"Add a hint: {prompt_hint}"
        )
    else:
        return _fallback_copy(prompt)

    return _call_llm(prompt, config)


def generate_all_ad_copy(
    product_name: str = "Your Book",
    config: Any = DEFAULT_CONFIG,
) -> Dict[str, str]:
    """Generate ad copy for all platforms (Amazon, Facebook, BookBub)."""
    result = {}
    for platform in ["amazon", "facebook", "bookbub"]:
        result[platform] = generate_ad_copy(platform, product_name, "", config)
    return result


def save_ad_copy(
    copy_data: Dict[str, str],
    path: str,
) -> None:
    """Save generated ad copy to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(copy_data, f, indent=2, ensure_ascii=False)