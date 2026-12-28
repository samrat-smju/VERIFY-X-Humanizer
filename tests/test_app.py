from fastapi.testclient import TestClient
from app.main import app
from app.services.similarity import compare
from app.services.ai_assessment import assess_writing

client = TestClient(app)

def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_empty_references_does_not_return_similarity_score():
    result = compare("A sentence.", [])
    assert result["similarity_percent"] is None

def test_reference_match():
    sentence = "The quick brown fox jumps over the lazy dog."
    result = compare(sentence, [sentence])
    assert result["similarity_percent"] == 100.0
    assert result["matches"]

def test_ai_assessment_does_not_fabricate_score():
    result = assess_writing("An academic sentence.")
    assert result["score"] is None
    assert result["status"] == "not_configured"

def test_analyze_api():
    response = client.post("/api/analyze", json={"text":"Example sentence.", "reference_texts":[]})
    assert response.status_code == 200
    assert response.json()["ai_writing_assessment"]["score"] is None

def test_unsupported_file_rejected():
    response = client.post("/api/extract", files={"file":("evil.exe", b"bad")})
    assert response.status_code == 415

def test_doi_format_rejected():
    response = client.post("/api/citations/verify", json={"doi":"not-a-doi"})
    assert response.status_code == 200
    assert response.json()["status"] == "invalid_format"
