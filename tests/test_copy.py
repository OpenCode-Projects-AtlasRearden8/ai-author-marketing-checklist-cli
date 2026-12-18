"""Tests for ad copy generation."""

from kdp_marketing.copy import (
    generate_ad_copy,
    generate_all_ad_copy,
    save_ad_copy,
    _fallback_copy,
)


def test_fallback_copy_amazon():
    """Test fallback copy generation for Amazon."""
    prompt = "Generate Amazon ad copy for Test Book"
    result = _fallback_copy(prompt)
    assert "AMAZON AD COPY VARIANT 1" in result
    assert "headline:" in result.lower()
    assert "description:" in result.lower()


def test_fallback_copy_facebook():
    """Test fallback copy generation for Facebook."""
    prompt = "Generate Facebook ad copy for Test Book"
    result = _fallback_copy(prompt)
    assert "FACEBOOK AD COPY VARIANT 1" in result
    assert "primary text:" in result.lower()
    assert "headline:" in result.lower()
    assert "cta:" in result.lower()


def test_fallback_copy_bookbub():
    """Test fallback copy generation for BookBub."""
    prompt = "Generate BookBub ad copy for Test Book"
    result = _fallback_copy(prompt)
    assert "BOOKBUB AD COPY VARIANT 1" in result
    assert "hook:" in result.lower()
    assert "bullet" in result.lower()


def test_generate_ad_copy_amazon():
    """Test generate_ad_copy for Amazon uses fallback."""
    result = generate_ad_copy("amazon", "Test Book")
    assert "AMAZON AD COPY VARIANT 1" in result
    assert "Test Book" in result or "Your Book" in result


def test_generate_ad_copy_facebook():
    """Test generate_ad_copy for Facebook uses fallback."""
    result = generate_ad_copy("facebook", "Test Book")
    assert "FACEBOOK AD COPY VARIANT 1" in result


def test_generate_ad_copy_bookbub():
    """Test generate_ad_copy for BookBub uses fallback."""
    result = generate_ad_copy("bookbub", "Test Book")
    assert "BOOKBUB AD COPY VARIANT 1" in result


def test_generate_all_ad_copy():
    """Test generate_all_ad_copy returns all three platforms."""
    result = generate_all_ad_copy("My Test Book")
    assert "amazon" in result
    assert "facebook" in result
    assert "bookbub" in result
    assert "AMAZON AD COPY VARIANT 1" in result["amazon"]
    assert "FACEBOOK AD COPY VARIANT 1" in result["facebook"]
    assert "BOOKBUB AD COPY VARIANT 1" in result["bookbub"]


def test_save_ad_copy():
    """Test save_ad_copy writes JSON file."""
    import tempfile
    import os
    import json

    copy_data = {"amazon": "test copy 1", "facebook": "test copy 2"}
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        tmp_path = f.name

    try:
        save_ad_copy(copy_data, tmp_path)
        with open(tmp_path, "r", encoding="utf-8") as f:
            loaded = json.load(f)
        assert loaded == copy_data
    finally:
        os.unlink(tmp_path)


def test_generate_ad_copy_case_insensitive():
    """Test platform names are case-insensitive."""
    result1 = generate_ad_copy("AMAZON", "Book")
    result2 = generate_ad_copy("Amazon", "Book")
    result3 = generate_ad_copy("amazon", "Book")
    assert result1 == result2 == result3