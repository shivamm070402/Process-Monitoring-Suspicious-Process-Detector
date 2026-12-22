# Process Monitoring & Suspicious Process Detector

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![JSON](https://img.shields.io/badge/JSON-000000?logo=json&logoColor=white)

A beginner-level Linux process monitoring application built with Python and FastAPI. It retrieves live process information through `psutil`, identifies processes that exceed fixed CPU or memory thresholds, and exposes the data through REST API endpoints.

**Project level:** Beginner  
**Duration:** 2–3 days  
**Primary environment:** Linux / WSL

## Table of Contents

- [Project Overview](#project-overview)
- [Aim](#aim)
- [Objectives](#objectives)
- [Implemented Features](#implemented-features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Virtual Environment Setup](#virtual-environment-setup)
- [Running the Application](#running-the-application)
- [REST API Documentation](#rest-api-documentation)
- [Alert Logic](#alert-logic)
- [Linux and Operating System Concepts](#linux-and-operating-system-concepts)
- [Cybersecurity Applications](#cybersecurity-applications)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Conclusion](#conclusion)

## Project Overview

Process monitoring is a core operating system and cybersecurity task. Administrators and security analysts inspect process identifiers, names, states, CPU consumption, and memory consumption to understand system activity and investigate abnormal behavior.

This project provides a small backend service that collects process information from the host system and returns it as JSON. It also creates a structured report and includes two resource-based alerts:

- CPU usage greater than 80%
- Memory usage greater than 500 MB

The alerting implementation is threshold-based. It does not use behavioral malware detection, machine learning, signatures, or process reputation data.

## Aim

The aim of this project is to build a practical Python REST API that demonstrates process monitoring, operating system concepts, resource usage calculation, JSON report generation, and basic suspicious-process indicators.

## Objectives

- Enumerate processes running on the Linux host.
- Return the PID, name, status, CPU percentage, and RAM usage.
- Retrieve details for a requested PID.
- Detect processes exceeding high CPU or memory thresholds.
- Generate a JSON report containing process and alert data.
- Demonstrate FastAPI routing and JSON API responses.
- Practice Linux, virtual environment, package, and server management.

## Implemented Features

| Feature | Implementation Status |
|---|---|
| Monitor running processes | Implemented |
| Display PID and process name | Implemented |
| Monitor CPU usage | Implemented |
| Monitor RAM usage | Implemented |
| Monitor process states | Implemented |
| Detect excessive CPU consumption | Implemented at greater than 80% |
| Detect excessive memory consumption | Implemented at greater than 500 MB |
| Generate JSON reports | Implemented for `/report` |
| Provide REST API endpoints | Implemented |
| Detect newly created processes | Not implemented |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Implements process collection, alert detection, report creation, and API integration |
| FastAPI | Provides a REST API framework and interactive API documentation |
| psutil | Cross-platform Python library used to enumerate processes and read process attributes |
| Linux Bash | Used for environment setup, package installation, virtual environments, and running the server |
| Uvicorn | ASGI server that runs the FastAPI application |
| JSON | Data format used for API responses and the generated report file |

## Prerequisites

- Linux or WSL
- Python 3.9 or newer
- `pip`
- `venv` support
- Bash shell
- Network access for dependency installation

On Debian or Ubuntu:

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```

Verify Python:

```bash
python3 --version
```

## Installation

Clone the repository:

```bash
git clone https://github.com/shivamm070402/Process-Monitoring-Suspicious-Process-Detector.git
cd Process-Monitoring-Suspicious-Process-Detector
```

The repository requires the dependencies listed in `requirements.txt`:

```text
psutil
fastapi
uvicorn
```

## Virtual Environment Setup

A virtual environment isolates project dependencies from system Python packages.

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Confirm that the environment is active:

```bash
which python
```

The command should return a path inside the project's `venv` directory.

To leave the virtual environment:

```bash
deactivate
```

## Running the Application

With the virtual environment active, start Uvicorn:

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Available interfaces:

| Interface | URL |
|---|---|
| Interactive Swagger documentation | `http://127.0.0.1:8000/docs` |
| Alternative ReDoc documentation | `http://127.0.0.1:8000/redoc` |
| API root | `http://127.0.0.1:8000/` |

For access from another machine or WSL port forwarding, the host can be changed to `0.0.0.0`:

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## REST API Documentation

### 1. API Status

**Method:** `GET`  
**Endpoint:** `/`

Example:

```bash
curl http://127.0.0.1:8000/
```

Example response:

```json
{
  "message": "Process Monitoring API Running"
}
```

### 2. List Processes

**Method:** `GET`  
**Endpoint:** `/processes`

Returns an array of process objects for the processes successfully read during the request.

Example:

```bash
curl http://127.0.0.1:8000/processes
```

Example response structure:

```json
[
  {
    "pid": 1,
    "name": "systemd",
    "status": "sleeping",
    "cpu_percent": 0.0,
    "memory_mb": 14.88
  }
]
```

Actual PIDs, names, CPU values, memory values, and process counts depend on the host system.

Processes that disappear or become inaccessible during enumeration are skipped. `psutil.NoSuchProcess`, `psutil.AccessDenied`, and `psutil.ZombieProcess` exceptions are handled.

### 3. Process Details

**Method:** `GET`  
**Endpoint:** `/processes/{pid}`

Returns basic details for a valid process PID.

Example:

```bash
curl http://127.0.0.1:8000/processes/1
```

Example response structure:

```json
{
  "pid": 1,
  "name": "systemd",
  "status": "sleeping",
  "memory_mb": 14.88
}
```

If the PID does not exist, the API returns HTTP `404` with this response shape:

```json
{
  "detail": "Process not found"
}
```

Only `psutil.NoSuchProcess` is handled in this endpoint. Invalid PID formatting is handled by the framework or may produce a `422` validation response.

### 4. Generate JSON Report

**Method:** `GET`  
**Endpoint:** `/report`

Collects current process data, identifies threshold alerts, saves the report to `reports/report.json`, and returns the report as JSON.

Example:

```bash
curl http://127.0.0.1:8000/report
```

Example response structure:

```json
{
  "timestamp": "ISO-8601 timestamp",
  "total_processes": 0,
  "processes": [],
  "alerts": []
}
```

The `timestamp` is generated when the endpoint runs. The `processes` array contains process objects, and `alerts` contains only processes that satisfy the configured CPU or memory conditions. The numeric values change with the host system and are not fixed.

## Alert Logic

The alert thresholds are implemented in `monitor.py`.

| Condition | Threshold | Reason |
|---|---:|---|
| CPU percentage | Greater than 80% | `High CPU usage` |
| RAM usage | Greater than 500 MB | `High memory usage` |

A process may produce two alerts if both CPU and memory thresholds are exceeded. The same process is evaluated independently for each condition.

The implementation does not persist an alert history. Repeated `/report` requests create fresh process measurements and overwrite `reports/report.json`.

## Linux and Operating System Concepts

### Process

A process is a running program instance. Linux assigns each process a PID. For example, retrieving PID 1 returns details for the init/systemd process.

```bash
ps -p 1
```

### Process State

Process states describe what a process is doing or waiting for. Examples include `sleeping`, `running`, and `zombie`. The API returns the status provided by `psutil`.

```bash
ps aux
```

### CPU Usage

CPU usage represents processor time consumed by a process. In this project, `psutil.Process.cpu_percent(interval=None)` requests the current process CPU percentage for the process object.

```bash
top
```

### Memory Usage

The API reads resident set size (RSS) and converts bytes to megabytes:

```text
memory_mb = RSS bytes / (1024 * 1024)
```

RSS represents the portion of process memory currently held in resident physical memory.

### Process Enumeration

`psutil.process_iter()` enumerates running processes and reads a selected set of attributes. If a process exits before its details are read, the application skips it instead of failing the entire request.

```bash
ps -eo pid,comm,state,%cpu,%mem
```

## Cybersecurity Applications

This project demonstrates a basic security monitoring workflow:

- Identify active processes.
- Compare resource usage with configured thresholds.
- Produce an inventory of processes for investigation.
- Generate a JSON artifact for later review.
- Investigate unexpected processes with unusual CPU or memory consumption.

Practical investigation can begin by correlating a suspicious PID with the following Linux commands:

```bash
ps -fp <PID>
ls -l /proc/<PID>/exe
cat /proc/<PID>/status
sudo lsof -p <PID>
```

`sudo` may be required when system policy restricts access to process details.

This application is **not** a complete intrusion detection system. A high resource threshold may be legitimate, and some malicious or low-resource processes may not trigger an alert.

## Testing

Testing is manual because no automated test suite is included in the repository.

### 1. Verify Installation

```bash
source venv/bin/activate
python -c "import fastapi, psutil, uvicorn; print('Dependencies available')"
```

Expected result: the command prints `Dependencies available` with no import errors.

### 2. Start the Server

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Expected result: Uvicorn reports that it is running and the server is accessible.

### 3. Test the API Root

```bash
curl -i http://127.0.0.1:8000/
```

Expected result: HTTP `200 OK` and the API status JSON.

### 4. Test Process Listing

```bash
curl -i http://127.0.0.1:8000/processes
```

Expected result: HTTP `200 OK` and a JSON array. The exact data depends on active processes.

### 5. Test Existing and Missing PIDs

```bash
curl -i http://127.0.0.1:8000/processes/1
curl -i http://127.0.0.1:8000/processes/999999
```

Expected result: the existing PID request is normally HTTP `200 OK`; the missing PID request returns HTTP `404 Not Found`. A PID that belongs to a restricted process may result in HTTP `404` depending on `psutil` access behavior.

### 6. Test Report Generation

```bash
curl -i http://127.0.0.1:8000/report
cat reports/report.json
```

Expected result: HTTP `200 OK`, valid JSON, and a report file in `reports/report.json`. Values and alert counts vary with the host.

## Project Structure

```text
Process-Monitoring-Suspicious-Process-Detector/
├── .gitignore
├── README.md
├── main.py
├── monitor.py
├── requirements.txt
└── reports/         # Created or used at runtime for report output
```

### Main Components

- `main.py` defines the FastAPI application and HTTP routes.
- `monitor.py` contains process enumeration, alert detection, and report generation.
- `requirements.txt` lists runtime dependencies.
- `.gitignore` excludes Python caches, virtual environments, and generated report data.
- `reports/report.json` is generated by the `/report` endpoint.

## Limitations

- Process detection is based only on CPU and memory thresholds.
- Newly created processes are not tracked.
- CPU measurements can change between calls.
- A process may be legitimate despite exceeding an alert threshold.
- Process visibility can vary by Linux permissions.
- Reports are stored locally and are not sent to a database or SIEM.
- There is no authentication or authorization on API endpoints.
- No automated tests are included.
- The API is intended for development and local monitoring, not direct internet exposure.
- Process names and PIDs do not establish malicious intent.

## Future Improvements

- Add baseline CPU and memory measurements.
- Add a rolling process history.
- Implement newly created and terminated process detection.
- Detect unusual process names or executable locations.
- Add configurable thresholds using environment variables.
- Add process command-line and executable-path details.
- Add persistent alert storage.
- Add authentication and role-based access control.
- Add Docker support.
- Add automated unit and API tests.
- Add scheduled monitoring and log rotation.
- Add event export to SIEM or central monitoring tools.
- Add a frontend dashboard for live visualizations.

## Conclusion

The Process Monitoring & Suspicious Process Detector demonstrates how Python, FastAPI, `psutil`, and Linux process concepts can be combined to build a backend monitoring service. It provides live process information, basic resource alerts, and JSON reporting through REST endpoints.

As a beginner-level project, it is suitable for learning API development and operating system monitoring. It should be used as a foundation for understanding process behavior and can be extended with process history, authentication, persistent storage, and stronger cybersecurity analytics.
