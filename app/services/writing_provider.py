import httpx
from app.config import settings

async def improve_text(text: str, instruction: str, citations: list[str]) -> dict:
    if not (settings.writing_api_key and settings.writing_model):
        raise RuntimeError("Writing provider is not configured. Set WRITING_API_KEY and WRITING_MODEL in .env.")
    base = settings.writing_api_base_url.rstrip("/")
    prompt = (
        "Revise the supplied passage according to the user's instruction. "
        "Preserve its factual meaning, uncertainty, technical terms, and every citation. "
        "Do not add sources, claims, or fabricated facts. Return only the revised passage.\n\n"
        f"Instruction: {instruction}\n"
        f"Citations to preserve: {', '.join(citations) if citations else 'None supplied'}\n"
        f"Passage:\n{text}"
    )
    headers = {"Authorization": f"Bearer {settings.writing_api_key}"}
    payload = {
        "model": settings.writing_model,
        "messages": [
            {"role": "system", "content": "You are a careful academic copy editor. You improve clarity, not detector scores or authorship concealment."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
    }
    async with httpx.AsyncClient(timeout=60, follow_redirects=True) as client:
        response = await client.post(f"{base}/chat/completions", headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
    choices = data.get("choices") or []
    revised = choices[0].get("message", {}).get("content") if choices else None
    if not isinstance(revised, str) or not revised.strip():
        raise RuntimeError("The configured writing provider returned no revised text.")
    return {"status": "completed", "provider": settings.writing_provider or "openai-compatible",
            "model": settings.writing_model, "original": text, "revised": revised.strip(),
            "citations_preserved_as_instructions": citations,
            "notice": "Review the revision for factual accuracy and citation correctness before accepting it."}
