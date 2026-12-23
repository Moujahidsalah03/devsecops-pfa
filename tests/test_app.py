import pytest

from app import create_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SQLITE_PATH", str(tmp_path / "t.db"))
    return create_app().test_client()


def test_add_and_list(client):
    assert client.post("/api/notes", json={"text": "bonjour"}).status_code == 201
    assert client.get("/api/notes").get_json()[0]["text"] == "bonjour"


def test_invalid(client):
    assert client.post("/api/notes", json={"text": ""}).status_code == 400


def test_sql_injection_is_harmless(client):
    client.post("/api/notes", json={"text": "secret"})
    assert client.get("/api/notes?q=' OR 1=1 --").get_json() == []


def test_xss_is_escaped(client):
    page = client.post("/notes", data={"text": "<script>x</script>"}).data
    assert b"<script>x" not in page
