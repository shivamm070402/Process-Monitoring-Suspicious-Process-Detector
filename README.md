# Process Monitoring & Suspicious Process Detector

A Python-based process monitoring API that lists running system processes, reports resource usage, and identifies processes that exceed configured CPU or memory thresholds.

## Features

- Lists running processes with PID, name, status, CPU usage, and memory usage.
- Generates alerts for processes using more than 80% CPU or more than 500 MB RAM.
- Provides process details by PID.
- Saves generated reports to `reports/report.json`.
- Exposes monitoring data through a FastAPI REST API.

## Requirements

- Linux or WSL
- Python 3.9 or newer
- `psutil`
- `fastapi`
- `uvicorn`

## Installation

Clone the repository:

```bash
git clone https://github.com/shivamm070402/Process-Monitoring-Suspicious-Process-Detector.git
cd Process-Monitoring-Suspicious-Process-Detector
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn main:app --reload
```

Open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- API root: `http://127.0.0.1:8000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API status |
| `GET` | `/processes` | List running processes |
| `GET` | `/processes/{pid}` | Get details for a process |
| `GET` | `/report` | Generate and return a JSON report |

Example:

```bash
curl http://127.0.0.1:8000/processes
curl http://127.0.0.1:8000/processes/1
curl http://127.0.0.1:8000/report
```

## Alert Thresholds

- High CPU usage: CPU usage greater than 80%.
- High memory usage: Memory usage greater than 500 MB.

These thresholds are defined in `monitor.py` and can be adjusted as needed.

## Project Structure

```text
process-monitor/
├── main.py          # FastAPI application and routes
├── monitor.py       # Process discovery, alert detection, and reporting
├── requirements.txt # Python dependencies
├── reports/         # Generated report output
└── README.md
```

## License

This project is currently without a license. Add a `LICENSE` file if you intend to define reuse and distribution terms.
