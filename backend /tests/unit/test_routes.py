
from unittest.mock import patch

import pytest

from main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


@patch("main.MainPage")
def test_index_route(mock_main_page, client):
    mock_main_page.return_value.render.return_value = "<h1>Certifications</h1>"

    response = client.get("/")

    assert response.status_code == 200
    assert b"Certifications" in response.data
    mock_main_page.assert_called_once()


@patch("main.CertificationsService")
def test_save_certification(mock_service, client):
    response = client.post(
        "/certifications",
        data={
            "certification_name": "Certified Kubernetes Adminstrator",
            "user_id": "1"
        }
    )

    mock_service.return_value.create_certification.assert_called_once_with(
        "Certified Kubernetes Adminstrator",
        1
    )

    assert response.status_code == 302
    assert response.location.endswith("/")
