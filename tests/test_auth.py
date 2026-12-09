from auth import generate_hash
import bcrypt
import pytest
import database

@pytest.fixture
def test_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_covid.db"
    monkeypatch.setattr(database, "DATABASE_NAME", test_db)

    database.create_tables()
def test_password_hashing():
    password = "TestPassword123"
    hashed_password = generate_hash(password)
    assert hashed_password != password
    assert bcrypt.checkpw(password.encode(), hashed_password.encode())

def test_correct_password():
    password = "SecurePassword123"
    hashed_password = generate_hash(password)
    result = bcrypt.checkpw(password.encode(), hashed_password.encode())
    assert result is True

def test_incorrect_password():
    password = "SecurePassword123"
    hashed_password = generate_hash(password)
    result = bcrypt.checkpw("WrongPassword".encode(), hashed_password.encode())
    assert result is False

def test_register_user(test_database):
    from auth import register_user
    success, message = register_user("TestUser", "SecurePassword123")
    assert success is True

def test_duplicate_user(test_database):
    from auth import register_user
    register_user("TestUser", "Password123")
    success, message = register_user("TestUser", "AnotherPassword")
    assert success is False

def test_login_user(test_database):
    from auth import register_user, login_user
    register_user("TestUser", "Password123")
    success, message = login_user("TestUser", "Password123")
    assert success is True