from flask import Flask, render_template, request, jsonify, send_from_directory, abort
from pathlib import Path
from datetime import datetime
from werkzeug.utils import secure_filename
import json, uuid

BASE_DIR = Path(__file__).resolve().parent
SAVE_DIR = BASE_DIR / "SavedNotes"
SAVE_DIR.mkdir(exist_ok=True)
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

def note_path(note_id):
    if not note_id or not all(c in "0123456789abcdef-" for c in note_id.lower()):
        abort(400)
    path = SAVE_DIR / f"{note_id}.json"
    if not path.exists():
        abort(404)
    return path

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/notes")
def list_notes():
    notes = []
    for path in SAVE_DIR.glob("*.json"):
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
            notes.append({
                "id": path.stem,
                "title": item.get("title", "Untitled note"),
                "updated": item.get("updated", "")
            })
        except (OSError, json.JSONDecodeError):
            continue
    notes.sort(key=lambda n: n["updated"], reverse=True)
    return jsonify(notes)

@app.post("/api/notes")
def save_note():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "Untitled note")).strip()[:100] or "Untitled note"
    content = str(data.get("content", ""))[:100000]
    note_id = str(data.get("id") or uuid.uuid4())
    if not all(c in "0123456789abcdef-" for c in note_id.lower()):
        return jsonify(error="Invalid note ID"), 400
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {"id": note_id, "title": title, "content": content, "updated": now}
    (SAVE_DIR / f"{note_id}.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return jsonify({"ok": True, "id": note_id, "title": title, "updated": now})

@app.get("/api/notes/<note_id>")
def get_note(note_id):
    data = json.loads(note_path(note_id).read_text(encoding="utf-8"))
    return jsonify(data)

@app.delete("/api/notes/<note_id>")
def delete_note(note_id):
    note_path(note_id).unlink()
    return jsonify(ok=True)

@app.get("/files/<path:filename>")
def download_file(filename):
    safe = secure_filename(filename)
    if safe != filename or not (SAVE_DIR / safe).is_file():
        abort(404)
    return send_from_directory(SAVE_DIR, safe, as_attachment=True)

if __name__ == "__main__":
    print("\\nAirType Studio is running at http://127.0.0.1:5000")
    print(f"Saved notes folder: {SAVE_DIR}\\n")
    app.run(host="127.0.0.1", port=5000, debug=False)
