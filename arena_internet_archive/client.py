"""Small, dependency-free client for Internet Archive public APIs.

No API key is required for the public search, metadata, and Wayback CDX
read endpoints. Respect upstream rate limits and item-level access rights.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from typing import Any


class ArchiveAPIError(RuntimeError):
    """Raised when Internet Archive returns an unusable response."""


class InternetArchiveClient:
    SEARCH_URL = "https://archive.org/advancedsearch.php"
    METADATA_URL = "https://archive.org/metadata/{identifier}"
    CDX_URL = "https://web.archive.org/cdx/search/cdx"

    def __init__(self, timeout: int = 20, user_agent: str = "GLOBAL-AI-WORLD-ARENA/1.0"):
        self.timeout = timeout
        self.user_agent = user_agent

    def _get_json(self, url: str) -> Any:
        request = urllib.request.Request(url, headers={"User-Agent": self.user_agent})
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as exc:
            raise ArchiveAPIError(f"Internet Archive request failed: {exc}") from exc

    @staticmethod
    def _bounded_limit(limit: int, maximum: int = 50) -> int:
        return max(1, min(int(limit), maximum))

    def search(self, query: str, *, fields: tuple[str, ...] = (
        "identifier", "title", "creator", "date", "mediatype", "description"
    ), page: int = 1, rows: int = 10) -> dict[str, Any]:
        """Search public Archive.org catalog records using Lucene query syntax."""
        if not query or not query.strip():
            raise ValueError("query must not be empty")
        params = {
            "q": query.strip(),
            "fl[]": list(fields),
            "page": max(1, int(page)),
            "rows": self._bounded_limit(rows),
            "output": "json",
        }
        url = self.SEARCH_URL + "?" + urllib.parse.urlencode(params, doseq=True)
        payload = self._get_json(url)
        response = payload.get("response", {})
        return {
            "query": query,
            "num_found": response.get("numFound", 0),
            "page": max(1, int(page)),
            "rows": response.get("docs", []),
        }

    def metadata(self, identifier: str) -> dict[str, Any]:
        """Return metadata and file listings for one Archive.org identifier."""
        if not re.fullmatch(r"[A-Za-z0-9._-]+", identifier or ""):
            raise ValueError("identifier contains unsupported characters")
        payload = self._get_json(self.METADATA_URL.format(
            identifier=urllib.parse.quote(identifier, safe="")
        ))
        return {
            "identifier": payload.get("metadata", {}).get("identifier", identifier),
            "metadata": payload.get("metadata", {}),
            "files": payload.get("files", []),
            "is_dark": payload.get("is_dark", False),
        }

    def wayback_lookup(self, url: str, *, from_year: int | None = None,
                       to_year: int | None = None, limit: int = 20) -> list[dict[str, str]]:
        """Find archived successful HTML snapshots for a URL via the CDX API."""
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("url must be an absolute http(s) URL")
        params: dict[str, Any] = {
            "url": url,
            "output": "json",
            "filter": ["statuscode:200", "mimetype:text/html"],
            "fl": "timestamp,original,statuscode,mimetype",
            "collapse": "digest",
            "limit": self._bounded_limit(limit),
        }
        if from_year is not None:
            params["from"] = str(int(from_year))
        if to_year is not None:
            params["to"] = str(int(to_year))
        request_url = self.CDX_URL + "?" + urllib.parse.urlencode(params, doseq=True)
        payload = self._get_json(request_url)
        if not payload:
            return []
        header, *records = payload
        names = header if isinstance(header, list) else []
        return [dict(zip(names, record)) for record in records if isinstance(record, list)]

    @staticmethod
    def snapshot_url(timestamp: str, original_url: str) -> str:
        """Build the canonical Wayback replay URL from returned CDX fields."""
        if not re.fullmatch(r"\d{14}", timestamp or ""):
            raise ValueError("timestamp must contain 14 digits")
        return f"https://web.archive.org/web/{timestamp}/{original_url}"
