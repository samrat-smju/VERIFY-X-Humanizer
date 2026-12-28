from app.config import settings

async def improve_text(text: str, instruction: str, citations: list[str]) -> dict:
    # Safe integration boundary: do not silently return fake AI output.
    if not (settings.writing_provider and settings.writing_api_key and settings.writing_model):
        raise RuntimeError("Writing provider is not configured. Set provider credentials in your local .env.")
    raise NotImplementedError(
        f"Provider adapter '{settings.writing_provider}' is not implemented yet. "
        "No external text has been sent."
    )
