"""Tests for KDP Author Marketing Checklist CLI."""

from kdp_marketing.checklists import (
    Checklist,
    ChecklistItem,
    get_checklist,
    list_checklists,
    LAUNCH_CHECKLIST,
    PROMO_CHECKLIST,
    SOCIAL_CHECKLIST,
    AD_COPY_CHECKLIST,
)


def test_list_checklists():
    """Test that all four checklist categories are available."""
    categories = list_checklists()
    assert categories == ["launch", "promo", "social", "ad-copy"]
    assert len(categories) == 4


def test_launch_checklist_has_items():
    """Test the launch checklist has exactly 10 items."""
    checklist = get_checklist("launch")
    assert checklist.name == "KDP Launch Timeline"
    assert checklist.category == "launch"
    assert len(checklist.items) == 10


def test_promo_checklist_has_items():
    """Test the promo checklist has 6 items."""
    checklist = get_checklist("promo")
    assert checklist.name == "Promotional Activities"
    assert checklist.category == "promo"
    assert len(checklist.items) == 6


def test_social_checklist_has_items():
    """Test the social checklist has 5 items."""
    checklist = get_checklist("social")
    assert checklist.name == "Social Media Scheduling"
    assert checklist.category == "social"
    assert len(checklist.items) == 5


def test_ad_copy_checklist_has_items():
    """Test the ad-copy checklist has 4 items."""
    checklist = get_checklist("ad-copy")
    assert checklist.name == "AI-Assisted Ad Copy"
    assert checklist.category == "ad-copy"
    assert len(checklist.items) == 4


def test_checklist_item_ids_unique_in_launch():
    """Test all launch checklist item IDs are unique."""
    ids = [item.id for item in LAUNCH_CHECKLIST.items]
    assert len(ids) == len(set(ids))


def test_checklist_item_ids_unique_in_promo():
    """All promo item IDs are unique."""
    ids = [item.id for item in PROMO_CHECKLIST.items]
    assert len(ids) == len(set(ids))


def test_checklist_item_ids_unique_in_social():
    """All social item IDs are unique."""
    ids = [item.id for item in SOCIAL_CHECKLIST.items]
    assert len(ids) == len(set(ids))


def test_checklist_item_ids_unique_in_ad_copy():
    """All ad-copy item IDs are unique."""
    ids = [item.id for item in AD_COPY_CHECKLIST.items]
    assert len(ids) == len(set(ids))


def test_markdown_output():
    """Test checklist Markdown export."""
    checklist = get_checklist("launch")
    md = checklist.to_markdown()
    assert "## KDP Launch Timeline" in md
    assert "| LC001" in md
    assert "| LC010" in md


def test_json_output():
    """Test checklist JSON export."""
    checklist = get_checklist("launch")
    data = checklist.to_json()
    assert isinstance(data, dict)
    assert data["name"] == "KDP Launch Timeline"
    assert "items" in data
    assert len(data["items"]) == 10


def test_markdown_save_and_load():
    """Test saving and loading Markdown."""
    from kdp_marketing.output import save_markdown, export_markdown
    import os
    import tempfile

    checklist = get_checklist("promo")
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        tmp_path = f.name

    try:
        save_markdown(checklist, tmp_path)
        with open(tmp_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "## Promotional Activities" in content
    finally:
        os.unlink(tmp_path)


def test_json_save_and_load():
    """Test saving and loading JSON."""
    from kdp_marketing.output import save_json, export_json
    import os
    import tempfile

    checklist = get_checklist("social")
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        tmp_path = f.name

    try:
        save_json(checklist, tmp_path)
        with open(tmp_path, "r", encoding="utf-8") as f:
            data = __import__("json").load(f)
        assert data["name"] == "Social Media Scheduling"
    finally:
        os.unlink(tmp_path)


def test_mark_complete():
    """Test marking checklist items complete."""
    checklist = get_checklist("launch")
    assert not any(item.completed for item in checklist.items)
    checklist.mark_complete("LC001")
    assert checklist.items[0].completed
    assert not checklist.items[1].completed


def test_to_markdown_empty_checklist():
    """Test empty checklist Markdown output."""
    empty = Checklist(name="Empty", category="test", description="")
    md = empty.to_markdown()
    assert "## Empty" in md


def test_to_json_empty_checklist():
    """Test empty checklist JSON output."""
    empty = Checklist(name="Empty", category="test", description="")
    data = empty.to_json()
    assert data["name"] == "Empty"
    assert data["category"] == "test"
    assert data["items"] == []