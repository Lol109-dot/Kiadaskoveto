
from datetime import date

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.main import app
from backend.database import Base, get_db
from backend.models import Expense


TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def test_expense_api():
    Base.metadata.create_all(bind=test_engine)

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            response = client.post(
                "/expenses",
                json={
                    "title": "Teszt pizza",
                    "amount": 2500,
                    "category": "Etel",
                    "date": "2026-12-21"
                }
            )

            assert response.status_code == 200

            data = response.json()

            assert data["title"] == "Teszt pizza"
            assert data["amount"] == 2500

            get_response = client.get("/expenses")

            assert get_response.status_code == 200
            assert len(get_response.json()) == 1

            db = TestingSessionLocal()
            try:
                saved = db.query(Expense).first()

                assert saved is not None
                assert saved.title == "Teszt pizza"
                assert saved.amount == 2500
                assert saved.date == date(2026, 12, 21)
            finally:
                db.close()

    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=test_engine)
#/ Fogalmamsincsmitírjak