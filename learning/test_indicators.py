import pytest

from learning.conftest import api_session
from learning.helpers import assert_field_type, assert_has_required_fields
from learning.test_indicators import test_profit_indicator_with_invalid_payload_do_not_leak_technical_details
base_url = "http://ya.ru"
profit_endpoint = "/service/api/sales/employee/indicators/profit"
employee_code = "00000450"
from learning.test_endpoint import TECHNICAL_ERROR_WORDS

def test_profit_indicator_contract (api_session, base_url, profit_endpoint, employee_code):
    response = api_session.post(
        f"{base_url} + {profit_endpoint}",
        json= {"code" : employee_code},
        timeout=60,
        )
    assert response.status_code == 200, \
        (f"Endpoint: {profit_endpoint}. "
        f"Получен статус код {response.status_code} вместо 200. "
        f"Ответ сервера: {response.text}")

    data = response.json()
    assert isinstance(data, dict), (
        f"Endpoint: {profit_endpoint}. "
        f"Не получается преобразовать ответ на запрос в формат dict"
    )

    assert assert_field_type(data, "total_fact", int), (
        f"Значение total_fact не найдено в ответе / имеет другой тип"
    )
    assert assert_field_type(data, "total_plan", int), (
        f"Значение total_plan не найдено в ответе / имеет другой тип"
    )
    assert assert_field_type(data["info"], "performance", [int, float]), (
        f"Значение performance не найдено в ответе / имеет другой тип"
    )
    assert assert_has_required_fields(data, "status")

# Негативный тест
test_profit_indicator_with_invalid_payload_do_not_leak_technical_details(
    api_session = api_session(),
    base_url = base_url,
    endpoint = profit_endpoint,
    payload = {"employee_code": employee_code},
)

response_text = response.lower()
for word in TECHNICAL_ERROR_WORDS:
    assert word not in response_text, (
        f"Endpoint: {endpoint}. "
        f"Payload: {payload}. "
        f"В ответе найдена техническая деталь: {word}. "
        f"Ответ: {response.text}"
    )
