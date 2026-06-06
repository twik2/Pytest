from learning.helpers import assert_field_type

profit_endpoint = "/service/api/sales/employee/indicators/profit"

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
    assert data["status"] == "OK", (
        f" Значение status получено {data['status']}, ожидали ОК "
    )