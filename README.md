# Log Analyzer

A production-ready Python log analyzer that parses server logs, handles malformed entries gracefully, and generates useful analytics reports.

---

## Features

- Parse server log files
- Detect malformed entries
- Analyze HTTP methods
- Analyze status codes
- Detect top IP addresses
- Generate traffic insights
- No external dependencies

---

## Project Structure

```bash
log-analyzer/
│
├── log_analyzer.py
├── README.md
├── ANSWERS.md
├── scripts/
│   └── generate_logs.py
│
└── logs/
```

---

## Setup

### Clone Repository

```bash
git clone <your-repo-url>
cd log-analyzer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

---

## Generate Logs

```bash
python scripts/generate_logs.py
```

This creates:

- logs/test_small.log
- logs/test_medium.log
- logs/test_large.log

---

## Run Analyzer

```bash
python log_analyzer.py logs/test_small.log
```

---

## Example Output

- Total lines processed
- Valid log entries
- HTTP method statistics
- Status code analysis
- Top IP addresses
- Parse errors

---

## Technologies Used

- Python 3
- Standard Library Only
- Git/GitHub