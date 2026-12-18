"""Allow running as python -m kdp_marketing."""

from .cli import main  # noqa: F401

if __name__ == "__main__":
    import sys
    sys.exit(main())