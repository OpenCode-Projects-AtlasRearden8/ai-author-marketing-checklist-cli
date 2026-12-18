"""KDP marketing checklists: launch timeline, promotional activities, social media scheduling."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Dict, Any


@dataclass
class ChecklistItem:
    """A single checklist item with status tracking."""
    id: str
    title: str
    description: str
    deadline_days: int  # days from launch
    completed: bool = False
    notes: str = ""


@dataclass
class Checklist:
    """A collection of checklist items with metadata."""
    name: str
    category: str  # "launch", "promo", "social", "ad-copy"
    items: List[ChecklistItem] = field(default_factory=list)
    description: str = ""

    def mark_complete(self, item_id: str) -> None:
        for item in self.items:
            if item.id == item_id:
                item.completed = True

    def to_markdown(self) -> str:
        lines = [f"## {self.name}"]
        lines.append("")
        lines.append(self.description)
        lines.append("")
        lines.append("| ID | Task | Deadline | Status | Notes |")
        lines.append("|----|------|----------|--------|-------|")
        for item in self.items:
            status = "✅" if item.completed else "❌"
            deadline = f"+{item.deadline_days}d" if item.deadline_days >= 0 else f"{item.deadline_days}d"
            lines.append(f"| {item.id} | {item.title} | {deadline} | {status} | {item.notes} |")
        return "\n".join(lines)

    def to_json(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "category": self.category,
            "description": self.description,
            "items": [
                {
                    "id": item.id,
                    "title": item.title,
                    "description": item.description,
                    "deadline_days": item.deadline_days,
                    "completed": item.completed,
                    "notes": item.notes,
                }
                for item in self.items
            ],
        }


# Launch timeline checklist (KDP-specific)
LAUNCH_CHECKLIST = Checklist(
    name="KDP Launch Timeline",
    category="launch",
    description="Critical milestones from 90 days pre-launch to post-launch.",
    items=[
        ChecklistItem(
            id="LC001",
            title="Enroll in KDP Select (if applicable)",
            description="Decide whether to enroll in KDP Select for Kindle Unlimited benefits.",
            deadline_days=-90,
        ),
        ChecklistItem(
            id="LC002",
            title="Set up Author Central profile",
            description="Claim your author page, upload bio, link social profiles.",
            deadline_days=-90,
        ),
        ChecklistItem(
            id="LC003",
            title="Design cover and interior formatting",
            description="Professional cover design; interior formatted for Kindle/MOBI.",
            deadline_days=-60,
        ),
        ChecklistItem(
            id="LC004",
            title="Upload manuscript to KDP",
            description="Upload ebook file, set price, select territories.",
            deadline_days=-30,
        ),
        ChecklistItem(
            id="LC005",
            title="Set up pre-order (if needed)",
            description="Enable pre-order for launch day availability.",
            deadline_days=-30,
        ),
        ChecklistItem(
            id="LC006",
            title="Schedule ARC distribution",
            description="Send advance review copies to reviewers 2-3 weeks pre-launch.",
            deadline_days=-30,
        ),
        ChecklistItem(
            id="LC007",
            title="Launch day: publish on KDP",
            description="Go live at optimal time (typically midnight PT).",
            deadline_days=0,
        ),
        ChecklistItem(
            id="LC008",
            title="Submit to BookBub Featured Deal",
            description="If eligible, submit for a featured deal promotion.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="LC009",
            title="Post-launch: send thank-you to ARC readers",
            description="Request reviews (follow Amazon guidelines).",
            deadline_days=7,
        ),
        ChecklistItem(
            id="LC010",
            title="Run Amazon Marketing Services (AMS) ads",
            description="Launch Sponsored Products campaigns.",
            deadline_days=14,
        ),
    ],
)

# Promotional activities checklist
PROMO_CHECKLIST = Checklist(
    name="Promotional Activities",
    category="promo",
    description="Post-launch promotional tactics with KDP-specific timing.",
    items=[
        ChecklistItem(
            id="PC001",
            title="Free day promotion (KDP Select)",
            description="Run a free day to boost visibility and reviews.",
            deadline_days=30,
        ),
        ChecklistItem(
            id="PC002",
            title="Countdown deal (KDP Select)",
            description="7-day countdown deal to maintain momentum.",
            deadline_days=60,
        ),
        ChecklistItem(
            id="PC003",
            title="Social media announcement sequence",
            description="3-2-1 countdown: launch day post, then weekly posts for 4 weeks.",
        ),
        ChecklistItem(
            id="PC004",
            title="Guest blog post or interview",
            description="Appear on book blogs, podcasts, or newsletters in your genre.",
            deadline_days=45,
        ),
        ChecklistItem(
            id="PC005",
            title="Email newsletter blast",
            description="Send to your mailing list with cover image and buy link.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="PC006",
            title="Goodreads Giveaway",
            description="Run a 14-day Goodreads giveaway.",
            deadline_days=45,
        ),
    ],
)

# Social media scheduling checklist
SOCIAL_CHECKLIST = Checklist(
    name="Social Media Scheduling",
    category="social",
    description="Platform-specific posting schedule for book promotion.",
    items=[
        ChecklistItem(
            id="SC001",
            title="Twitter/X: launch day thread",
            description="Pin launch announcement; engage with genre hashtags.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="SC002",
            title="Instagram: cover reveal + behind-the-scenes",
            description="Carousel post: cover, title page, writing space photos.",
            deadline_days=-30,
        ),
        ChecklistItem(
            id="SC003",
            title="Facebook author page: event announcement",
            description="Create a Facebook Event for the launch day.",
            deadline_days=-14,
        ),
        ChecklistItem(
            id="SC004",
            title="LinkedIn: author bio + book mention",
            description="Post about your new release in professional context.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="SC005",
            title="Pinterest: book pin + mood board",
            description="Create a mood board pin with cover, genre tropes, inspo.",
            deadline_days=-14,
        ),
    ],
)

# AI-assisted ad copy generation checklist
AD_COPY_CHECKLIST = Checklist(
    name="AI-Assisted Ad Copy",
    category="ad-copy",
    description="Generate platform-specific ad copy variants using local LLM.",
    items=[
        ChecklistItem(
            id="AC001",
            title="Generate Amazon ad copy",
            description="3 headline + description variants for Amazon Marketing Services.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="AC002",
            title="Generate Facebook ad copy",
            description="Primary text + headline + CTA variants for Facebook Ads.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="AC003",
            title="Generate BookBub ad copy",
            description="Short hook + bullet benefits compliant with BookBub specs.",
            deadline_days=0,
        ),
        ChecklistItem(
            id="AC004",
            title="Review & select best variant",
            description="Human review of AI-generated variants; save winner.",
            deadline_days=1,
        ),
    ],
)


def get_checklist(category: str) -> Checklist:
    """Return the Checklist for the given category."""
    mapping = {
        "launch": LAUNCH_CHECKLIST,
        "promo": PROMO_CHECKLIST,
        "social": SOCIAL_CHECKLIST,
        "ad-copy": AD_COPY_CHECKLIST,
    }
    return mapping.get(category, Checklist(name="Unknown", category=category))


def list_checklists() -> List[str]:
    """Return available checklist category names."""
    return ["launch", "promo", "social", "ad-copy"]