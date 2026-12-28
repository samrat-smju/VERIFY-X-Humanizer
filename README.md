# VERIFY X Humanizer

An academic document workspace foundation with document extraction, transparent text analysis, reference metadata verification, selective revision, and a Windows desktop wrapper.

## Features in this initial repository commit

- Upload TXT, DOCX, PDF, and PPTX files and extract selectable text.
- Compare sentences against reference text explicitly supplied by the user.
- AI-writing assessment endpoint returns an **unavailable / not validated** result, not a fabricated probability. This is an honest integration boundary, not a trained detector.
- DOI/reference verification through Crossref's public works API.
- Selective rewriting provider adapter interface; without a configured provider it returns HTTP 503 and never silently simulates an LLM response.
- Windows desktop wrapper using pywebview (optional extra).
- Pytest coverage and GitHub Actions CI.

## Important limitations

Similarity matching in this build is a local comparison against user-provided references, not a search of Turnitin, iThenticate, or a global corpus. It is not a plagiarism verdict. AI-writing patterns cannot reliably establish authorship; the application does not claim that they can. The detector module is deliberately a transparent placeholder until a representative, licensed, independently evaluated classifier exists. No bypass or evasion features are provided.

## Run (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

## Run tests

```powershell
pytest
```

## Desktop preview

```powershell
python -m pip install -r requirements-desktop.txt
python desktop.py
```

The desktop shell starts the local FastAPI server and opens a native window. For release builds, package and sign the executable, test on clean Windows VMs, and review pywebview's deployment guidance.

## Environment

Copy `.env.example` to `.env`. No API keys are required for the core app. Configure a writing provider only through environment variables; never commit secrets.

## Next steps

1. Add authentication, private storage, retention/deletion workflows, malware scanning, and per-user quotas before public hosting.
2. Add a validated AI-writing assessment model only after dataset licensing, English/Bangla coverage, calibration, and false-positive tests are ready.
3. Add export preserving DOCX/PPTX formatting, OCR jobs, and a fuller rich-text editor.
4. Add DOI reference parsing/import and citation-style formatting.
5. Build, sign, and test Windows installers on actual Windows machines.
