# Process Monitoring & Suspicious Process Detector for Linux

A FastAPI and Python application for monitoring processes on Linux and WSL environments. It reads process information through `psutil`, reports CPU and memory usage, and generates alerts when configurable thresholds are exceeded.

The application uses Linux process data from the `/proc` interface through `psutil`. Running with a regular user account allows access to the user's processes; elevated privileges may be required to inspect processes owned by other users.

## Features

- Lists running processes with PID, name, status, CPU usage, and memory usage.
- Generates alerts for processes using more than 80% CPU or more than 500 MB RAM.
- Provides process details by PID.
- Saves generated reports to `reports/report.json`.
- Exposes monitoring data through a FastAPI REST API.

## Linux Requirements

- Linux distribution or WSL
- Python 3.9 or newer
- `python3-venv` for Debian and Ubuntu-based distributions
- Network access for package installation and API requests

Install Python and virtual environment support on Debian or Ubuntu:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

## Installation

Clone the repository:

```bash
git clone https://github.com/shivamm070402/Process-Monitoring-Suspicious-Process-Detector.git
cd Process-Monitoring-Suspicious-Process-Detector
```

Create and activate an isolated Python environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API on Linux

```bash
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Open locally:

- Swagger UI: `http://127.0.0.1:8000/docs`
- API root: `http://127.0.0.1:8000`
- On WSL, use `http://localhost:8000` from Windows if port forwarding is available.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API status |
| `GET` | `/processes` | List running processes |
| `GET` | `/processes/{pid}` | Get details for a process |
| `GET` | `/report` | Generate and return a JSON report |

Example:

```bash
curl http://127.0.0.1:8000/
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
