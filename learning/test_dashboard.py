import pytest

response_data = {
    "status": "OK",
    "info": {
        "total_fact": 100,
        "total_plan": 200,
        "performance": 50,
    }
}


# Helper assert_required_fields

def assert_required_fields(data, required_fields):
    for field in required_fields:
        assert field in data, f"Нет поля {field}. Полный ответ:{data}"

# Helper: собирает тестовый response_data
def make_response_data(status, total_fact, total_plan, performance):
    return {
        "status": status,
        "info": {
            "total_fact": total_fact,
            "total_plan": total_plan,
            "performance": performance
        }
    }

# 1 тест, что status == "OK"
def test_status_in_response_data():
    assert response_data["status"] == "OK"

# 2 тест, что есть поле info
def test_info_in_response_data():
    assert "info" in response_data

# 3 contract-тест, что внутри info есть total_fact, total_plan, performance
def test_contract():
    required_info_fields = [
        "total_fact",
        "total_plan",
        "performance",
    ]

assert_required_fields(response_data["info"], required_info_fields)

# 4 Параметризация для проверки нескольких вариантов response_data
@pytest.mark.parametrize("status,total_fact,total_plan,performance", [
    ("OK", 100, 200, 50),
    ("OK", 200, 200, 50),
    ("ERROR", 300, 400, 123),
])

def test_variables_response_data(status, total_fact, total_plan, performance):
    data = make_response_data(
       status = status,
       total_fact = total_fact,
       total_plan = total_plan,
       performance = performance,
   )

    assert "status" in data
    assert "info" in data

    assert data["status"] == status
    assert data["info"]["total_fact"] == total_fact
    assert data["info"]["total_plan"] == total_plan
    assert data["info"]["performance"] == performance

# 5 negative-тест, что в ошибке нет traceback, sql, procedure.

def test_negative_error_does_not_leak_technical_details():
    error_response = {
       "status": "ERROR",
       "message": "Некорректный code"
   }
    response_text = str(error_response).lower()

    assert "traceback" not in response_text
    assert "sql" not in response_text
    assert "procedure" not in response_text
    assert "sp_salesdashboard" not in response_text