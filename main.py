import argparse
import json
from collections import defaultdict
from tabulate import tabulate

def parse_logs(file_paths):
    """Парсит лог-файлы и собирает данные по эндпоинтам."""
    endpoint_data = defaultdict(lambda: {"count": 0, "total_response_time": 0.0})

    for file_path in file_paths:
        with open(file_path, "r") as file:
            for line in file:
                log_entry = json.loads(line)
                endpoint = log_entry["url"]
                response_time = log_entry["response_time"]

                endpoint_data[endpoint]["count"] += 1
                endpoint_data[endpoint]["total_response_time"] += response_time

    return endpoint_data

def generate_report(endpoint_data):
    """Генерирует отчет в виде списка для табличного отображения."""
    report = []
    for endpoint, data in endpoint_data.items():
        total_requests = data["count"]
        avg_response_time = data["total_response_time"] / total_requests
        report.append([endpoint, total_requests, round(avg_response_time, 3)])
    return report

def main():
    parser = argparse.ArgumentParser(description="Process log files and generate reports.")
    parser.add_argument("--file", nargs="+", required=True, help="Paths to log files.")
    parser.add_argument("--report", choices=["average"], required=True, help="Type of report to generate.")
    args = parser.parse_args()

    # Парсим логи
    endpoint_data = parse_logs(args.file)

    # Генерируем отчет
    if args.report == "average":
        report = generate_report(endpoint_data)
        print(tabulate(report, headers=["Handler", "Total", "Avg Response Time"], tablefmt="grid"))

if __name__ == "__main__":
    main()
