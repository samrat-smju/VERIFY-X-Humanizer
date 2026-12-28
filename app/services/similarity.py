from difflib import SequenceMatcher
import re

def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?।])\s+", text) if s.strip()]

def compare(text: str, references: list[str]) -> dict:
    if not references:
        return {"similarity_percent": None, "matches": [], "notice": "No reference supplied."}
    refs = [s for source in references for s in split_sentences(source)]
    matches = []
    for sentence in split_sentences(text):
        strength = max((SequenceMatcher(None, sentence.casefold(), ref.casefold()).ratio() for ref in refs), default=0.0)
        if strength >= 0.78:
            matches.append({"sentence": sentence, "match_strength": round(strength * 100, 1)})
    tokens = re.findall(r"\w+", text.casefold())
    ref_tokens = set(re.findall(r"\w+", " ".join(references).casefold()))
    overlap = sum(token in ref_tokens for token in tokens) / max(len(tokens), 1)
    return {"similarity_percent": round(overlap * 100, 1), "matches": matches,
            "notice": "Rough lexical overlap against only user-provided references; not a plagiarism verdict or commercial checker score."}
