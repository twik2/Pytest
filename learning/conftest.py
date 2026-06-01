import pytest
import requests


@pytest.fixture
def base_url():
    return "http://example.com"


@pytest.fixture
def api_session():
    return requests.Session()