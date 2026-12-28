from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=200_000)
    reference_texts: list[str] = Field(default_factory=list, max_length=20)

class RewriteRequest(BaseModel):
    text: str = Field(min_length=1, max_length=20_000)
    instruction: str = Field(default="Improve clarity and academic tone without changing meaning.", max_length=1000)
    citations: list[str] = Field(default_factory=list, max_length=100)

class DOIRequest(BaseModel):
    doi: str = Field(min_length=3, max_length=300)
