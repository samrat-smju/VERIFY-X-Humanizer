from app.config import settings

async def improve_text(text: str, instruction: str, citations: list[str]) -> dict:
    if not (settings.writing_provider and settings.writing_api_key and settings.writing_model):
        raise RuntimeError("Writing provider is not configured. Set provider credentials in .env.")
    raise NotImplementedError("A provider-specific adapter is not implemented yet; no external text was sent.")
