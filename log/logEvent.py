# config/logEvent.py

import os
import re
from pathlib import Path
from datetime import datetime

# Archivo de log por defecto: config/monitorLog.txt
defaultLogFile = Path(__file__).resolve().parent / "logsFile.log"
currentLogFile = defaultLogFile

def setLogFileName(fileName: str):
    global currentLogFile
    currentLogFile = Path(__file__).resolve().parent / fileName

_tokenRe = re.compile(r"\d{5,}:[A-Za-z0-9_-]{30,}")

def redact(text: str) -> str:
    """Убирает всё похожее на токен бота (и сам BOT_TOKEN) из текста."""
    token = os.environ.get("BOT_TOKEN", "").strip()
    if token:
        text = text.replace(token, "<redacted>")
    return _tokenRe.sub("<redacted>", text)

def logEvent(eventMsg: str):
    eventMsg = redact(str(eventMsg))
    print(eventMsg, flush=True)
    try:
        currentLogFile.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().isoformat(timespec="seconds")
        with open(currentLogFile, "a", encoding="utf-8") as f:
            f.write(f"{timestamp} | {eventMsg}\n")
    except Exception:
        pass
