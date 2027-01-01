from unittest.mock import patch
from main import app
import pytest


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Sankranthi Subhakankshalu!' in response.data


@patch('main.save_greeting_to_gcs')
def test_personalized_tenglish_greeting(mock_save_gcs, client):
    response = client.post('/', data={'name': 'Anupam'})
    assert response.status_code == 200
    assert b'Happy Sankranthi &amp; Pongal, Anupam!' in response.data
    assert b'Anupam' in response.data
    mock_save_gcs.assert_called_once()
