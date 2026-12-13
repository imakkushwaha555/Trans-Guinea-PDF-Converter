"""Check for app updates against the GitHub releases API."""

from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request

logger = logging.getLogger(__name__)

GITHUB_API = "https://api.github.com/repos/imakkushwaha555/Trans-Guinea-PDF-Converter/releases/latest"


def check_for_update(current_version: str) -> dict[str, str] | None:
    """Return update info dict if a newer release exists, else None.

    The dict has keys: version, url, body. Returns None on any error or
    when no update is available.
    """
    try:
        request = urllib.request.Request(
            GITHUB_API,
            headers={"Accept": "application/vnd.github+json", "User-Agent": "Trans-Guinea-PDF-Converter"},
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Unexpected response from GitHub.")
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as exc:
        logger.warning("Update check failed: %s", exc)
        return None

    latest = data.get("tag_name", "").lstrip("v")
    if not latest or latest == current_version:
        return None

    return {
        "version": latest,
        "url": data.get("html_url", ""),
        "body": data.get("body", ""),
    }
