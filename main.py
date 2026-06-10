#!/usr/bin/env python
"""Runnable entrypoint for the Music workspace."""

from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Sequence

REQUIREMENTS = [
    "django",
    "pymongo",
    "python-dotenv",
    "django-crispy-forms",
    "crispy-bootstrap4",
    "mongoengine",
]


def get_package_version(package: str) -> str:
    try:
        return version(package)
    except PackageNotFoundError:
        return "not installed"


def main(argv: Sequence[str] | None = None) -> int:
    print("Music workspace entrypoint")
    print("Target stack: Django + MongoDB + dotenv + crispy forms")
    print(f"Working directory: {Path.cwd()}")
    print("")
    print("Installed requirement versions:")
    for package in REQUIREMENTS:
        print(f"- {package}: {get_package_version(package)}")
    print("")
    print("Use this script as the application entrypoint for the workspace.")
    print("If this project becomes a Django app, start here or replace it with a manage.py entrypoint.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
