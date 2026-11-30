import app as campus


def test_add_and_get_note(tmp_path):
    campus.DB = str(tmp_path / "test.db")
    client = campus.app.test_client()
    r = client.post("/notes", json={"title": "DevOps", "body": "SAST demo"})
    assert r.status_code == 201
    r = client.get("/notes/1")
    assert r.get_json()["title"] == "DevOps"


def test_missing_note(tmp_path):
    campus.DB = str(tmp_path / "test.db")
    client = campus.app.test_client()
    assert client.get("/notes/99").status_code == 404