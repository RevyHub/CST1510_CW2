import pytest
import database
from auth import register_user

@pytest.fixture
def test_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_covid.db"
    monkeypatch.setattr(database, "DATABASE_NAME", test_db)
    database.create_tables()
    register_user("TestUser", "Password123")
    conn = database.connect_db()
    user_id = conn.execute(
        "SELECT id FROM users WHERE username = ?",
        ("TestUser",)
    ).fetchone()[0]
    conn.close()
    return user_id

def test_add_and_read_favourite(test_database):
    user_id = test_database
    success, message = database.add_favourite(user_id, "Angola", "Monitor cases")
    favourites = database.get_favourites(user_id)
    assert success is True
    assert len(favourites) == 1
    assert favourites[0][1] == "Angola"

def test_update_favourite(test_database):
    user_id = test_database
    database.add_favourite(user_id, "Angola",  "Old notes")
    favourite_id = database.get_favourites(user_id)[0][0]
    success, message = database.update_favourite(user_id, favourite_id, "Updated notes")
    favourites = database.get_favourites(user_id)
    assert success is True
    assert favourites[0][2] == "Updated notes"

def test_delete_favourite(test_database):
    user_id = test_database
    database.add_favourite(user_id, "Angola", "Monitor cases")
    favourite_id = database.get_favourites(user_id)[0][0]
    success, message = database.delete_favourite(user_id, favourite_id)
    favourites = database.get_favourites(user_id)
    assert success is True
    assert favourites == []