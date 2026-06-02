def assert_has_required_fields(data, required_fields):
    for field in required_fields:
        assert field in data, f"Нет поля {field}. Полный ответ: {data}"


def assert_field_type(data, field, expected_type):
    assert isinstance(data[field], expected_type), (
        f"Поле {field} имеет неверный тип. "
        f"Ожидали {expected_type}, получили {type(data[field])}. "
        f"Значение: {data[field]}"
    )

