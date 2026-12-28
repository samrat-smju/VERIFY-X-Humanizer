def assess_writing(text: str) -> dict:
    # An evidence-based detector needs representative licensed training/evaluation corpora.
    # Do not invent scores or infer authorship from stylistic heuristics.
    return {
        "status": "not_configured",
        "score": None,
        "label": "No validated detector configured",
        "confidence": None,
        "limitations": [
            "Text-only AI detection is probabilistic and can produce false positives and false negatives.",
            "A detector score must never be treated as proof of authorship or misconduct.",
            "This build has no trained classifier or benchmarked English/Bangla evaluation dataset."
        ],
        "recommendation": "Review drafting history, sources, notes, and the author's process instead of relying on an automated detector."
    }
