"""AI-assisted ad copy generation using local OpenAI-compatible endpoint (default Ollama)."""

from __future__ import annotations

import json
from typing import List, Dict, Any

from .config import DEFAULT_CONFIG
from .checklists import ChecklistItem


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
        # Fallback: return template-based copy without LLM call
        return _fallback_copy(prompt)


def _fallback_copy(prompt: str) -> str:
    """Generate copy using templates when LLM is unavailable."""
    if "Amazon" in prompt:
        return """AMAZON AD COPY VARIANT 1:
 headline: "A New Way to Master AI"
 description: "Learn AI tools, agents, and automation step-by-step. No coding required. Start today."

AMAZON AD COPY VARIANT 2:
 headline: "AI Made Simple for Authors"
 description: "From prompts to agents/MCP - your plain English guide to local AI and automation."

AMAZON AD COPY VARIANT 3:
 headline: "Free AI Coding Guide"
 description: "Beginner-friendly AI tools and templates for authors. No API keys needed."

Facebook AD COPY VARIANT 1:
 primary text: "Struggling with AI? You're not alone. This manual breaks down AI into plain English steps anyone can follow. Get your copy today!"
 headline: "AI Made Simple"
 CTA: "Learn More"

Facebook AD COPY VARIANT 2:
 primary text: "From ChatGPT to local LLMs - discover the AI tools you actually need. No subscription required. Check out The Massive AI Manual."
 headline: "Local AI for Authors"
 CTA: "Shop Now"

BookBub AD COPY VARIANT 1:
 hook: "Tired of overhyped AI books? This one actually delivers step-by-step guidance."
 bullets: ["No API keys required - works with local LLMs like Ollama", "Beginner-friendly, written by a nurse turned AI author", "Practical tools you can use today - from prompts to agents/MCP"]

BookBub AD COPY VARIANT 2:
 hook: "The AI manual written like a friend: plain English, step by step."
 bullets: ["Beginner AI education without the jargon", "Practical templates for prompts and agents", "Perfect for KDP authors launching their first book"]"""
    if "Facebook" in prompt:
        return """Facebook AD COPY VARIANT 1:
 primary text: "Struggling with AI? You're not alone. This manual breaks down AI into plain English steps anyone can follow. Get your copy today!"
 headline: "AI Made Simple"
 CTA: "Learn More"

Facebook AD COPY VARIANT 2:
 primary text: "From ChatGPT to local LLMs - discover the AI tools you actually need. No subscription required. Check out The Massive AI Manual."
 headline: "Local AI for Authors"
 CTA: "Shop Now"

Facebook AD COPY VARIANT 3:
 primary text: "Free AI coding guide for authors - learn prompts, agents, and automation without writing code. Perfect for KDP publishers."
 headline: "Free AI for Authors"
 CTA: "Learn More"

Facebook AD COPY VARIANT 4:
 primary text: "From AI novice to confident user: your step-by-step guide to local AI, agents/MCP, and free coding tools."
 headline: "AI for Everyone"
 CTA: "Learn More"

BookBub AD COPY VARIANT 1:
 hook: "Tired of overhyped AI books? This one actually delivers step-by-step guidance."
 bullets: ["No API keys required - works with local LLMs like Ollama", "Beginner-friendly, written by a nurse turned AI author", "Practical tools you can use today - from prompts to agents/MCP"]

BookBub AD COPY VARIANT 2:
 hook: "The AI manual written like a friend: plain English, step by step."
 bullets: ["Beginner AI education without the jargon", "Practical templates for prompts and agents", "Perfect for KDP authors launching their first book"]

BookBub AD COPY VARIANT 3:
 hook: "Want AI without the monthly subscription? This guide works with local LLMs (Ollama) and requires no API keys."
 bullets: ["Free coding tools and prompt templates included", "Step-by-step local AI setup", "Ideal for authors on a budget"]"""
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
        prompt = f"""Generate 3 Amazon Marketing Services ad copy variants for "{product_name}". Each variant should have:
- 1 headline (max 40 characters)
- 1 description (max 200 characters)

Focus on: beginner-friendly AI tools, no API keys required, local LLMs like Ollama, step-by-step guides.

Format as: "HEADLINE: [text]" then "DESCRIPTION: [text]" for each of 3 variants.
Add a hint: {prompt_hint}"""
    elif platform_lower == "facebook":
        prompt = f"""Generate 4 Facebook ad copy variants for "{product_name}". Each variant should have:
- primary text (max 125 characters)
- headline (max 40 characters)  
- CTA button text

Focus on: beginner-friendly AI, local LLMs, no API keys, practical for authors.

Format as: "PRIMARY TEXT: [text]" then "HEADLINE: [text]" then "CTA: [text]" for each of 4 variants.
Add a hint: {prompt_hint}"""
    elif platform_lower == "bookbub":
        prompt = f"""Generate 3 BookBub ad copy variants for "{product_name}". Each variant should have:
- hook (max 80 characters)
- 3 benefit bullets (max 40 characters each)

Focus on: no API keys required, local-first, beginner-friendly, KDP author focused.

Format as: "HOOK: [text]" then "BULLET 1: [text]" then "BULLET 2: [text]" then "BULLET 3: [text]" for each of 3 variants.
Add a hint: {prompt_hint}"""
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