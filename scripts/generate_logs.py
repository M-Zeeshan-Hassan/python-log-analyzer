import random
import os
from datetime import datetime, timedelta

METHODS = ["GET", "POST", "PUT", "DELETE", "PATCH"]

PATHS = [
    "/api/users",
    "/api/login",
    "/api/products",
    "/api/orders",
    "/api/payments",
    "/api/dashboard"
]

STATUS_CODES = [200, 201, 204, 400, 401, 404, 500]


def generate_ip():
    return f"192.168.1.{random.randint(1, 255)}"


def generate_log_line(timestamp):
    ip = generate_ip()
    method = random.choice(METHODS)
    path = random.choice(PATHS)
    status = random.choice(STATUS_CODES)
    response_time = f"{random.randint(50, 5000)}ms"

    return f"{timestamp} {ip} {method} {path} {status} {response_time}"


def generate_malformed_line():
    malformed = [
        "INVALID LOG ENTRY",
        "2024-03-15T14:23:01Z GET",
        "random text random text",
        "",
        "192.168.1.1 POST /api/users"
    ]

    return random.choice(malformed)


def create_log_file(filename, lines_count, malformed_ratio=0.08):
    logs = []

    base_time = datetime.now()

    valid_count = int(lines_count * (1 - malformed_ratio))
    malformed_count = lines_count - valid_count

    for i in range(valid_count):
        timestamp = (base_time + timedelta(seconds=i)).strftime("%Y-%m-%dT%H:%M:%SZ")
        logs.append(generate_log_line(timestamp))

    for _ in range(malformed_count):
        logs.append(generate_malformed_line())

    random.shuffle(logs)

    with open(filename, "w") as file:
        file.write("\n".join(logs))

    print(f"Generated: {filename}")


if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)

    create_log_file("logs/test_small.log", 1000)
    create_log_file("logs/test_medium.log", 10000)
    create_log_file("logs/test_large.log", 100000)