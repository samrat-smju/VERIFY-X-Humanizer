import re
import httpx
from app.config import settings

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)

async def verify_doi(doi: str) -> dict:
    cleaned = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", doi.strip(), flags=re.I)
    match = DOI_RE.search(cleaned)
    if not match:
        return {"status": "invalid_format", "doi": cleaned, "record": None}
    normalized = match.group(0).rstrip(".,;")
    params = {"mailto": settings.crossref_mailto} if settings.crossref_mailto else {}
    async with httpx.AsyncClient(timeout=12, follow_redirects=True) as client:
        response = await client.get("https://api.crossref.org/works/" + normalized, params=params)
    if response.status_code == 404:
        return {"status": "not_found", "doi": normalized, "record": None}
    response.raise_for_status()
    item = response.json().get("message", {})
    return {"status": "verified_metadata", "doi": normalized, "record": {
        "title": (item.get("title") or [None])[0],
        "authors": [" ".join(filter(None, [a.get("given"), a.get("family")])) for a in item.get("author", [])],
        "container_title": (item.get("container-title") or [None])[0],
        "publisher": item.get("publisher"), "type": item.get("type"), "url": item.get("URL")},
        "notice": "Crossref metadata match only; not confirmation that the work supports the cited claim."}
