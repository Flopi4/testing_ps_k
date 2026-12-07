import json
import sqlite3
from contextlib import closing

import pytest

from app import create_app, export_tasks, init_db, read_export


@pytest.fixture
def paths(tmp_path):
    return tmp_path / "test.db", tmp_path / "tasks.json"


@pytest.fixture
def client(paths):
    db_path, json_path = paths
    app = create_app(db_path, json_path)
    return app.test_client()


def db_rows(db_path):
    with closing(sqlite3.connect(db_path)) as conn:
        return conn.execute("SELECT id, title FROM tasks ORDER BY id").fetchall()


def json_tasks(json_path):
    return json.loads(json_path.read_text(encoding="utf-8"))


def test_export_tasks_writes_json(paths):
    db_path, json_path = paths
    init_db(db_path)
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Вивчити pytest",))
        conn.commit()

    export_tasks(db_path, json_path)

    assert json_tasks(json_path) == [{"id": 1, "title": "Вивчити pytest"}]


def test_export_empty_list(paths):
    db_path, json_path = paths
    init_db(db_path)

    export_tasks(db_path, json_path)

    assert json_tasks(json_path) == []


def test_read_export_corrupted_json(tmp_path):
    broken = tmp_path / "broken.json"
    broken.write_text("{ це не JSON", encoding="utf-8")

    with pytest.raises(ValueError):
        read_export(broken)


def test_init_db_creates_table(paths):
    db_path, _ = paths
    init_db(db_path)

    with closing(sqlite3.connect(db_path)) as conn:
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tasks'"
        ).fetchall()

    assert tables == [("tasks",)]


def test_create_task(client, paths):
    db_path, json_path = paths

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Вивчити pytest"}
    assert db_rows(db_path) == [(1, "Вивчити pytest")]
    assert json_tasks(json_path) == [{"id": 1, "title": "Вивчити pytest"}]


def test_two_tasks_order_in_db(client, paths):
    db_path, _ = paths

    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    assert db_rows(db_path) == [(1, "Перше завдання"), (2, "Друге завдання")]


def test_get_tasks_empty_returns_200(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


def test_get_tasks_returns_created(client):
    client.post("/tasks", json={"title": "Вивчити pytest"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == [{"id": 1, "title": "Вивчити pytest"}]


def test_post_without_title_returns_400(client, paths):
    db_path, _ = paths

    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()
    assert db_rows(db_path) == []


@pytest.mark.parametrize("payload", [{"title": ""}, {"title": "   "}, {"title": 5}])
def test_post_invalid_title_returns_400(client, payload):
    response = client.post("/tasks", json=payload)

    assert response.status_code == 400


def test_post_without_json_returns_400(client):
    response = client.post("/tasks", data="не json")

    assert response.status_code == 400


def test_delete_task_removes_from_db_and_json(client, paths):
    db_path, json_path = paths
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.delete("/tasks/1")

    assert response.status_code == 200
    assert response.get_json() == {"deleted": 1}
    assert db_rows(db_path) == [(2, "Друге завдання")]
    assert json_tasks(json_path) == [{"id": 2, "title": "Друге завдання"}]


def test_delete_unknown_task_returns_404(client):
    response = client.delete("/tasks/999")

    assert response.status_code == 404
