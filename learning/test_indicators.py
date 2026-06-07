import pytest

from learning.helpers import assert_field_type, assert_has_required_fields


PROFIT_ENDPOINT = "/service/api/sales/employee/indicators/profit"


TECHNICAL_ERROR_WORDS = [
    "traceback",
    "sql",
    "procedure",
    "exception",
    "stack trace",
    "sp_salesdashboard",
]


INVALID_PAYLOADS = [
    {},
    {"code": ""},
    {"code": "invalid_code"},
    {"code": None},
    {"code": 123},
]


def test_profit_indicator_contract(api_session, base_url, employee_code):
    response = api_session.post(
        f"{base_url}{PROFIT_ENDPOINT}",
        json={"code": employee_code},
        timeout=60,
    )

    assert response.status_code == 200, (
        f"Endpoint: {PROFIT_ENDPOINT}. "
        f"Получен статус код {response.status_code} вместо 200. "
        f"Ответ сервера: {response.text}"
    )

    data = response.json()

    assert isinstance(data, dict), (
        f"Endpoint: {PROFIT_ENDPOINT}. "
        f"Ожидали JSON-объект, получили: {type(data)}"
    )

    assert "status" in data, (
        f"Endpoint: {PROFIT_ENDPOINT}. Нет поля status. Полный ответ: {data}"
    )

    assert "info" in data, (
        f"Endpoint: {PROFIT_ENDPOINT}. Нет поля info. Полный ответ: {data}"
    )

    assert_field_type(data, "status", str)
    assert_field_type(data, "info", dict)

    required_info_fields = [
        "total_fact",
        "total_plan",
        "performance",
    ]

    assert_has_required_fields(data["info"], required_info_fields)

    assert_field_type(data["info"], "total_fact", int)
    assert_field_type(data["info"], "total_plan", int)
    assert_field_type(data["info"], "performance", (int, float))

    assert data["status"] == "OK", (
        f"Endpoint: {PROFIT_ENDPOINT}. "
        f"Статус в ответе - {data['status']}, вместо OK"
    )


@pytest.mark.parametrize("payload", INVALID_PAYLOADS)
def test_profit_indicator_with_invalid_payload_do_not_leak_technical_details(
    api_session,
    base_url,
    payload,
):
    response = api_session.post(
        f"{base_url}{PROFIT_ENDPOINT}",
        json=payload,
        timeout=60,
    )

    assert response.status_code != 500, (
        f"Endpoint: {PROFIT_ENDPOINT}. "
        f"Payload: {payload}. "
        f"Сервер упал с 500. Ответ: {response.text}"
    )

    response_text = response.text.lower()

    for word in TECHNICAL_ERROR_WORDS:
        assert word not in response_text, (
            f"Endpoint: {PROFIT_ENDPOINT}. "
            f"Payload: {payload}. "
            f"В ответе найдена техническая деталь: {word}. "
            f"Ответ: {response.text}"
        )