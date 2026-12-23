import os
import sqlite3
import time

from flask import Flask, jsonify, render_template_string, request

URL = os.environ.get("DATABASE_URL", "")
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Notes</title></head>
<body><h1>Notes</h1><form method="post" action="/notes"><input name="text" required maxlength="200">
<button>Ajouter</button></form><ul>{% for n in notes %}<li>{{ n.text }}</li>{% endfor %}</ul></body></html>"""


def query(sql, params=()):
    """Requêtes paramétrées uniquement (%s), adaptées pour SQLite en test."""
    if URL:
        import psycopg
        conn = psycopg.connect(URL)
    else:
        conn = sqlite3.connect(os.environ.get("SQLITE_PATH", "/tmp/notes.db"))
        sql = sql.replace("%s", "?")
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        rows = cur.fetchall() if cur.description else []
        conn.commit()
        return rows
    finally:
        conn.close()


def init_db():
    key = "SERIAL PRIMARY KEY" if URL else "INTEGER PRIMARY KEY AUTOINCREMENT"
    for attempt in range(30):
        try:
            query(f"CREATE TABLE IF NOT EXISTS notes (id {key}, text VARCHAR(200) NOT NULL)")
            return
        except Exception:
            if attempt == 29:
                raise
            time.sleep(1)


def create_app():
    app = Flask(__name__)
    init_db()

    def notes(term=""):
        rows = query("SELECT id, text FROM notes WHERE text LIKE %s ORDER BY id", (f"%{term}%",))
        return [{"id": r[0], "text": r[1]} for r in rows]

    def add(text):
        text = str(text or "").strip()
        if not text or len(text) > 200:
            return False
        query("INSERT INTO notes (text) VALUES (%s)", (text,))
        return True

    @app.get("/")
    def index():
        return render_template_string(PAGE, notes=notes())

    @app.post("/notes")
    def add_form():
        if not add(request.form.get("text")):
            return "Texte invalide", 400
        return render_template_string(PAGE, notes=notes())

    @app.get("/api/notes")
    def list_api():
        return jsonify(notes(request.args.get("q", "")))

    @app.post("/api/notes")
    def add_api():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not add(data.get("text")):
            return jsonify(error="texte invalide"), 400
        return jsonify(ok=True), 201

    @app.after_request
    def headers(resp):
        resp.headers["Content-Security-Policy"] = "default-src 'self'; form-action 'self'; frame-ancestors 'none'"
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        return resp

    return app


def register_vulnerable(app):
    @app.get("/api/unsafe")
    def unsafe():
        term = request.args.get("q", "")
        conn = sqlite3.connect("/tmp/notes.db")
        return jsonify(conn.cursor().execute(f"SELECT * FROM notes WHERE text = '{term}'").fetchall())
