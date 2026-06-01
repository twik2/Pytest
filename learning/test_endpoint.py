import pytest


WIDGET_ENDPOINTS = [
    "/service/api/sales/employee/widget/income",
    "/service/api/sales/employee/widget/kuch",
    "/service/api/sales/employee/widget/checks",
    "/service/api/sales/employee/widget/checklist",
    "/service/api/sales/employee/widget/gross",
]


def assert_has_required_fields(data, required_fields):
    for field in required_fields:
        assert field in data, f"Нет поля {field}. Полный ответ: {data}"

def assert_field_type(data, field, expected_type):
    assert isinstance(data[field], expected_type), (
        f"Поле {field} имеет неверный тип."
        f"Ожидали {expected_type}, получили {type(data[field])}."
        f"Значение: {data[field]}"
    )
    assert_field_type(data, "status", str)
    assert_field_type(data, "info", dict)
    assert_field_type(data["info"], "total_fact", int)
    assert_field_type(data["info"], "total_plan", int)
    assert_field_type(data["info"], "performance", int)


@pytest.mark.parametrize("endpoint", WIDGET_ENDPOINTS)
def test_widgets_contract(api_session, base_url, endpoint):
    response = api_session.post(
        f"{base_url}{endpoint}",
        json={"code": "00000450"},
        timeout=60,
    )

    # 1. status_code == 200
    assert response.status_code == 200, (
        f"Endpoint: {endpoint}. "
        f"Получен статус код {response.status_code} вместо 200. "
        f"Ответ сервера: {response.text}"
    )

    # 2. ответ можно превратить в JSON
    data = response.json()

    assert isinstance(data, dict), (
        f"Endpoint: {endpoint}. "
        f"Ожидали JSON-объект, получили: {type(data)}"
    )

    # 3. в ответе есть поле "status"
    assert "status" in data, (
        f"Endpoint: {endpoint}. Нет поля status. Полный ответ: {data}"
    )

    # 4. в ответе есть поле "info"
    assert "info" in data, (
        f"Endpoint: {endpoint}. Нет поля info. Полный ответ: {data}"
    )

    # 5. внутри "info" есть total_fact, total_plan, performance
    required_info_fields = [
        "total_fact",
        "total_plan",
        "performance",
    ]

    assert_has_required_fields(data["info"], required_info_fields)

    # 6. status == "OK"
    assert data["status"] == "OK", (
        f"Endpoint: {endpoint}. "
        f"Статус в ответе - {data['status']}, вместо OK"
    )