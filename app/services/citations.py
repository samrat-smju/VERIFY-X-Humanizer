import re
import httpx
from app.config import settings

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)

async def verify_doi(doi: str) -> dict:
    cleaned = doi.strip()
    cleaned = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", cleaned, flags=re.I)
    match = DOI_RE.search(cleaned)
    if not match:
        return {"status": "invalid_format", "doi": cleaned, "record": None}
    normalized = match.group(0).rstrip(".,;")
    headers = {"User-Agent": "VERIFY-X-Humanizer/0.1"}
    params = {"mailto": settings.crossref_mailto} if settings.crossref_mailto else {}
    url = "https://api.crossref.org/works/" + normalized
    async with httpx.AsyncClient(timeout=12, follow_redirects=True) as client:
        response = await client.get(url, headers=headers, params=params)
    if response.status_code == 404:
        return {"status": "not_found", "doi": normalized, "record": None}
    response.raise_for_status()
    message = response.json().get("message", {})
    return {
        "status": "verified_metadata",
        "doi": normalized,
        "record": {
            "title": (message.get("title") or [None])[0],
            "authors": [
                " ".join(filter(None, [a.get("given"), a.get("family")]))
                for a in message.get("author", [])
            ],
            "published": message.get("published-print") or message.get("published-online") or message.get("created"),
            "container_title": (message.get("container-title") or [None])[0],
            "publisher": message.get("publisher"),
            "type": message.get("type"),
            "url": message.get("URL"),
        },
        "notice": "Crossref metadata match only; it does not prove that the cited work supports the claim."
    }
