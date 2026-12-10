#!/usr/bin/env python
"""Root Django management entry point delegating to the web/ project directory."""
import os
import sys
from pathlib import Path


def main():
    """Run administrative tasks with web/ on sys.path."""
    web_dir = str(Path(__file__).resolve().parent / "web")
    if web_dir not in sys.path:
        sys.path.insert(0, web_dir)

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
