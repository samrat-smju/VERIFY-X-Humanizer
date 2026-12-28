"""Optional Windows native window wrapper. Install requirements-desktop.txt first."""
import threading
import time
import uvicorn
import webview
from app.config import settings

def serve():
    uvicorn.run("app.main:app", host=settings.host, port=settings.port, log_level="warning")

if __name__ == "__main__":
    threading.Thread(target=serve, daemon=True).start()
    time.sleep(1.2)
    webview.create_window("VERIFY X Humanizer", f"http://{settings.host}:{settings.port}", width=1360, height=900)
    webview.start()
