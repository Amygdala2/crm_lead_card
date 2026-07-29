"""Тесты API мини-карточки лида CRM."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from crm_lead_card.database import Base, get_db
from crm_lead_card.main import app
from crm_lead_card.models import Lead  # noqa: F401 — регистрация таблицы в metadata


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    engine.dispose()


VALID_PAYLOAD = {
    "client_name": "Иван Петров",
    "phone": "+7 900 123-45-67",
    "source": "cold",
    "responsible": "lidorub",
    "stage": "new",
    "tz_requested": False,
}


def test_create_lead_success(client: TestClient):
    response = client.post("/api/leads", json=VALID_PAYLOAD)
    assert response.status_code == 201
    body = response.json()
    assert body["client_name"] == "Иван Петров"
    assert body["phone"] == "+7 900 123-45-67"
    assert body["source_label"] == "Холодный"
    assert body["responsible_label"] == "Лидоруб"
    assert body["stage_label"] == "Новый лид"
    assert body["tz_requested_label"] == "Нет"


def test_create_lead_validation_empty_name(client: TestClient):
    payload = {**VALID_PAYLOAD, "client_name": "   "}
    response = client.post("/api/leads", json=payload)
    assert response.status_code == 422


def test_create_lead_validation_empty_phone(client: TestClient):
    payload = {**VALID_PAYLOAD, "phone": ""}
    response = client.post("/api/leads", json=payload)
    assert response.status_code == 422


def test_list_leads_after_create(client: TestClient):
    client.post("/api/leads", json=VALID_PAYLOAD)
    response = client.get("/api/leads")
    assert response.status_code == 200
    leads = response.json()
    assert len(leads) == 1
    assert leads[0]["client_name"] == "Иван Петров"


def test_index_page(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert "Добавление лида в CRM" in response.text
    assert 'id="lead-form"' in response.text


def test_webhook_log_stub(client: TestClient):
    response = client.post("/api/leads/webhook-log", json=VALID_PAYLOAD)
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "accepted"
    assert body["payload"]["client_name"] == "Иван Петров"
