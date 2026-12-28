from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_windows_launch_scripts_exist():
    assert (ROOT / "run_windows.bat").is_file()
    assert (ROOT / "run_desktop_windows.bat").is_file()
    assert (ROOT / "build_windows.bat").is_file()

def test_quick_start_mentions_supported_python():
    content = (ROOT / "run_windows.bat").read_text(encoding="utf-8")
    assert "Python 3.11+" in content
    assert "requirements.txt" in content
    assert "uvicorn app.main:app" in content
