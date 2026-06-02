import os

import pytest
import requests
from dotenv import load_dotenv


load_dotenv()


@pytest.fixture
def base_url():
    url = os.getenv("BASE_URL")

    assert url, (
        "Не задан BASE_URL. "
        "Создай файл .env в корне проекта и добавь туда BASE_URL=http://example.com"
    )

    return url.rstrip("/")


@pytest.fixture
def employee_code():
    code = os.getenv("EMPLOYEE_CODE")

    assert code, (
        "Не задан EMPLOYEE_CODE. "
        "Добавь в .env строку EMPLOYEE_CODE=00000450"
    )

    return code


@pytest.fixture
def api_session():
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
    })

    return session