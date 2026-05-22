# ANSWERS

## 1. How to Run the Project

### Setup

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Generate Logs

```bash
python scripts/generate_logs.py
```

### Run Analyzer

```bash
python log_analyzer.py logs/test_small.log
```

---

## 2. Why Python?

I chose Python because:

- Simple syntax
- Fast development
- Strong standard library
- Excellent for text parsing
- Great readability
- No external dependencies required

Python is ideal for log processing and scripting tasks.

---

## 3. Edge Case Handling

One important edge case handled was malformed log lines.

Example:

```bash
INVALID LOG ENTRY
```

Instead of crashing, the parser skips invalid entries and continues processing.

This ensures robustness and fault tolerance.

---

## 4. AI Usage

I used AI tools for:

- Understanding parser architecture
- Improving report formatting
- Learning edge-case handling
- Improving documentation structure

All code was reviewed, modified, and tested manually.

---

## 5. Improvements for Future

Possible future improvements:

- JSON export support
- Dashboard visualization
- Regex-based parsing
- Real-time log streaming
- Multithreaded processing
- Performance optimization