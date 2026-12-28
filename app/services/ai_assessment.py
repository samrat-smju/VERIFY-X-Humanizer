def assess_writing(text: str) -> dict:
    # A validated detector requires licensed representative training and evaluation data.
    return {"status": "not_configured", "score": None, "confidence": None,
            "label": "No validated detector configured",
            "limitations": ["AI-writing detectors can produce false positives and false negatives.",
                            "A detector result is not proof of authorship or misconduct.",
                            "No trained classifier or benchmarked English/Bangla dataset is installed."]}
