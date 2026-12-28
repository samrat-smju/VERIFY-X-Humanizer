# VERIFY X Humanizer

A local-first academic document workspace for extracting documents, comparing text against sources you provide, checking DOI metadata through Crossref, and requesting careful writing revisions through an optional OpenAI-compatible API provider.

## Included

- Browser workspace for pasting text and uploading TXT, DOCX, PDF, and PPTX.
- Text extraction with paragraph/table and slide content support where available.
- Sentence-level matching against reference text supplied by the user.
- Crossref DOI metadata lookup.
- Optional selective writing revision through an OpenAI-compatible Chat Completions endpoint.
- Windows desktop window using pywebview.
- Pytest suite and GitHub Actions CI.

## Honest capability boundaries

- The AI-writing detector is **not implemented**. The app returns an explicit unconfigured status rather than inventing an AI probability. Reliable authorship classification needs a representative licensed dataset, calibration, and independent false-positive evaluation.
- Similarity is limited to text references the user supplies. It is not Turnitin, iThenticate, or a global web/database plagiarism scan.
- Crossref confirms DOI metadata exists and returns indexed metadata; it does not prove that a paper supports a particular claim.
- Rewriting improves clarity and academic style. It does not bypass AI detectors or conceal authorship.
- Scanned PDF OCR, authentication, hosted multi-user storage, full-format-preserving document export, and a signed installer are not included in this development build.

## Fast start on Windows 10/11

1. Install Python 3.11 or newer from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Download this repository and extract the ZIP, or clone it:
   `git clone https://github.com/samrat-smju/VERIFY-X-Humanizer.git`
3. Double-click `run_windows.bat`.
4. The script creates a virtual environment, installs requirements, and starts the app. Open http://127.0.0.1:8000 if it does not open automatically. Keep the terminal window open while using the app.

## Windows desktop window

Double-click `run_desktop_windows.bat`. It installs the optional desktop dependencies and opens the app in a native WebView window.

## Build a Windows executable

Run `build_windows.bat` on a Windows machine. The packaged application is written to `dist\VERIFYX\`. This is an unsigned development build; test it on a clean Windows machine before distributing it. SmartScreen warnings may appear until a legitimate code-signing certificate is used.

## Configure writing revision (optional)

Copy `.env.example` to `.env` and set:

- `WRITING_API_BASE_URL`: OpenAI-compatible API base URL (default OpenAI endpoint).
- `WRITING_API_KEY`: your provider API key.
- `WRITING_MODEL`: model name supported by that endpoint.

Keep `.env` private. Never commit API keys. The core document, similarity, and DOI features run without an AI provider key.

## Run tests

```powershell
py -m pip install -r requirements.txt
py -m pytest -q
```

## Research and release checklist

Before public deployment, add authentication, private storage, retention/deletion controls, malware scanning, quotas, OCR, export fidelity tests, a validated AI-writing research model, and clean-machine Windows installer testing.
