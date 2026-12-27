import os

# Pengaturan khusus pengujian, harus diatur sebelum aplikasi diimpor
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "kunci-rahasia-khusus-pengujian-1234567890abcdef"
os.environ["ADMIN_EMAIL"] = "admin@kostkit.com"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import auth
import main
import models  # noqa: F401  (agar semua tabel terdaftar)
from database import Base

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    main.app.dependency_overrides[main.get_db] = override_get_db
    main.app.dependency_overrides[auth.get_db] = override_get_db
    yield
    Base.metadata.drop_all(bind=engine)
    main.app.dependency_overrides.clear()


@pytest.fixture
def client():
    return TestClient(main.app)