import pytest
import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from main import parse_logs, generate_report


@pytest.fixture
def log_data():
    """Тестовые данные для логов."""
    return [
        {"@timestamp": "2025-06-22T13:57:32+00:00", "status": 200, "url": "/api/context/...", "request_method": "GET", "response_time": 0.024, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:32+00:00", "status": 200, "url": "/api/context/...", "request_method": "GET", "response_time": 0.02, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:32+00:00", "status": 200, "url": "/api/homeworks/...", "request_method": "GET", "response_time": 0.06, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:34+00:00", "status": 200, "url": "/api/specializations/...", "request_method": "GET", "response_time": 0.016, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:34+00:00", "status": 200, "url": "/api/users/...", "request_method": "GET", "response_time": 0.072, "http_user_agent": "..."},
    ]


def test_parse_logs(tmp_path, log_data):
    """Тест функции parse_logs."""
    # Создаем временный лог-файл
    log_file = tmp_path / "test.log"
    with open(log_file, "w") as f:
        for entry in log_data:
            f.write(json.dumps(entry) + "\n")

    # Парсим лог-файл
    result = parse_logs([str(log_file)])

    # Проверяем результаты
    assert result["/api/context/..."]["count"] == 2
    assert result["/api/context/..."]["total_response_time"] == 0.044
    assert result["/api/homeworks/..."]["count"] == 1
    assert result["/api/homeworks/..."]["total_response_time"] == 0.06
    assert result["/api/specializations/..."]["count"] == 1
    assert result["/api/specializations/..."]["total_response_time"] == 0.016
    assert result["/api/users/..."]["count"] == 1
    assert result["/api/users/..."]["total_response_time"] == 0.072


def test_generate_report(log_data):
    """Тест функции generate_report."""
    # Данные для теста
    endpoint_data = {
        "/api/context/...": {"count": 2, "total_response_time": 0.044},
        "/api/homeworks/...": {"count": 1, "total_response_time": 0.06},
        "/api/specializations/...": {"count": 1, "total_response_time": 0.016},
        "/api/users/...": {"count": 1, "total_response_time": 0.072},
    }

    # Генерируем отчет
    report = generate_report(endpoint_data)

    # Проверяем результаты
    assert report == [
        ["/api/context/...", 2, 0.022],
        ["/api/homeworks/...", 1, 0.06],
        ["/api/specializations/...", 1, 0.016],
        ["/api/users/...", 1, 0.072],
    ]


def test_integration(tmp_path, log_data):
    """Интеграционный тест для всего скрипта."""
    # Создаем временный лог-файл
    log_file = tmp_path / "test.log"
    with open(log_file, "w") as f:
        for entry in log_data:
            f.write(json.dumps(entry) + "\n")

    # Парсим лог-файл
    endpoint_data = parse_logs([str(log_file)])

    # Генерируем отчет
    report = generate_report(endpoint_data)

    # Проверяем результаты
    assert report == [
        ["/api/context/...", 2, 0.022],
        ["/api/homeworks/...", 1, 0.06],
        ["/api/specializations/...", 1, 0.016],
        ["/api/users/...", 1, 0.072],
    ]
