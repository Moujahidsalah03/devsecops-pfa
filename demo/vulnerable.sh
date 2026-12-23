#!/usr/bin/env bash
# Cree une branche volontairement vulnerable (demonstration locale uniquement).
set -e
git switch -c demo/vulnerable
cat >> app/__init__.py <<'PY'


def register_vulnerable(app):
    @app.get("/api/unsafe")
    def unsafe():
        term = request.args.get("q", "")
        conn = sqlite3.connect("/tmp/notes.db")
        return jsonify(conn.cursor().execute(f"SELECT * FROM notes WHERE text = '{term}'").fetchall())
PY
echo "requests==2.19.1" >> requirements.txt
git commit -am "demo: injection SQL et dependance vulnerable"
echo "Poussez avec : git push -u origin demo/vulnerable"
