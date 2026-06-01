# TO DO LIST
# 1. status_code == 200
# 2. ответ можно превратить в JSON
# 3. в ответе есть поле "status"
# 4. в ответе есть поле "info"
# 5. внутри "info" есть total_fact, total_plan, performance
# 6. status == "OK"

import pytest
import requests
from pygments.lexers import data

endpoint = "/service/api/sales/employee/widget/income"

def assert_has_requires_fields(data, required_fields):
    for field in required_fields:
        assert field in data, f"Нет поля {field}. Полный ответ: {data}"


def test_income_widget_contract(api_session, base_url):
    response = api_session.post(
        f"{base_url}{endpoint}",
        json={"code": "00000450"},
        timeout=60,
    )


#1. status_code == 200

    assert response.status_code == 200, (
        f"Получен статус код {response.status_code} вместо 200. "
        f"Ответ сервера: {response.text}"
    )

#2. ответ можно превратить в JSON
data = response.json()
assert isinstance(data, dict), f"Ожидали JSON-объект, получили: {type(data)}"

# 3. в ответе есть поле "status"
assert  "status" in data, f"Нет поля status. Полный ответ: {data}"

# 4. в ответе есть поле "info"
assert "info" in data, f"Нет поля info. Полный ответ: {data}"

# 5. внутри "info" есть total_fact, total_plan, performance
required_info_fields = [
    "total_fact",
    "total_plan",
    "perfomance",
]

assert_has_requires_fields(data["info"], required_info_fields)
# 6. status == "OK"
assert data["status"] == "OK", (
    f"Статус в ответе - {data['status']}, вместо OK"
)