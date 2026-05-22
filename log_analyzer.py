import sys
from collections import defaultdict

class LogAnalyzer:
    def __init__(self):
        self.total_lines = 0
        self.valid_lines = 0
        self.status_codes = defaultdict(int)
        self.methods = defaultdict(int)
        self.ip_addresses = defaultdict(int)

    def parse_line(self, line):
        parts = line.strip().split()

        if len(parts) < 6:
            return None

        try:
            timestamp = parts[0]
            ip = parts[1]
            method = parts[2]
            path = parts[3]
            status = int(parts[4])
            response_time = parts[5]

            return {
                "timestamp": timestamp,
                "ip": ip,
                "method": method,
                "path": path,
                "status": status,
                "response_time": response_time
            }

        except:
            return None

    def analyze_file(self, file_path):
        with open(file_path, "r") as file:
            for line in file:
                self.total_lines += 1

                parsed = self.parse_line(line)

                if parsed:
                    self.valid_lines += 1

                    self.status_codes[parsed["status"]] += 1
                    self.methods[parsed["method"]] += 1
                    self.ip_addresses[parsed["ip"]] += 1

    def print_report(self):
        print("\n===== LOG ANALYSIS REPORT =====\n")

        print(f"Total Lines: {self.total_lines}")
        print(f"Valid Lines: {self.valid_lines}")

        print("\nHTTP Methods:")
        for method, count in self.methods.items():
            print(f"{method}: {count}")

        print("\nStatus Codes:")
        for code, count in self.status_codes.items():
            print(f"{code}: {count}")

        print("\nTop IP Addresses:")
        for ip, count in self.ip_addresses.items():
            print(f"{ip}: {count}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python log_analyzer.py <logfile>")
        sys.exit(1)

    analyzer = LogAnalyzer()
    analyzer.analyze_file(sys.argv[1])
    analyzer.print_report()