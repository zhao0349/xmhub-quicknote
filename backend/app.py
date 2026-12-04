"""A one-page NAS notebook, served as a WSGI application behind the Hub."""
import json
import os
from pathlib import Path
import tempfile


def reply(start, status, value):
    body = json.dumps(value, ensure_ascii=False).encode("utf-8")
    start(status, [("Content-Type", "application/json; charset=utf-8"), ("Content-Length", str(len(body))),
                   ("Cache-Control", "no-store")])
    return [body]


def application(environ, start):
    if environ["PATH_INFO"] != "/api/note":
        return reply(start, "404 Not Found", {"error": "找不到此页面"})
    file = Path(os.environ["XMHUB_DATA_DIR"]) / "note.txt"
    if environ["REQUEST_METHOD"] == "GET":
        try:
            text = file.read_text(encoding="utf-8")
        except FileNotFoundError:
            text = ""
        return reply(start, "200 OK", {"text": text})
    if environ["REQUEST_METHOD"] != "POST":
        return reply(start, "405 Method Not Allowed", {"error": "不支持此操作"})
    try:
        size = int(environ.get("CONTENT_LENGTH", ""))
        if not 0 < size <= 100000:
            raise ValueError
        text = json.loads(environ["wsgi.input"].read(size))["text"]
        if not isinstance(text, str) or len(text) > 16000:
            raise ValueError
        body = text.encode("utf-8")
    except (KeyError, ValueError, TypeError):
        return reply(start, "400 Bad Request", {"error": "便笺最多可保存 16000 字。"})
    file.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile(dir=file.parent, delete=False) as temporary:
        try:
            temporary.write(body)
            temporary.close()
            os.replace(temporary.name, file)
        finally:
            Path(temporary.name).unlink(missing_ok=True)
    return reply(start, "200 OK", {"saved": True})
