import psutil
import json
from datetime import datetime

def get_processes():

    processes = []

    for proc in psutil.process_iter(
        ['pid', 'name', 'status', 'memory_info']
    ):
        try:
            info = proc.info

            # CPU usage measurement
            cpu = proc.cpu_percent(interval=None)

            # RAM usage in MB
            memory = info['memory_info'].rss / (1024 * 1024)

            processes.append({
                "pid": info['pid'],
                "name": info['name'],
                "status": info['status'],
                "cpu_percent": cpu,
                "memory_mb": round(memory, 2)
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    return processes


def detect_alerts(processes):

    alerts = []

    for process in processes:

        if process["cpu_percent"] > 80:
            alerts.append({
                "pid": process["pid"],
                "name": process["name"],
                "reason": "High CPU usage"
            })

        if process["memory_mb"] > 500:
            alerts.append({
                "pid": process["pid"],
                "name": process["name"],
                "reason": "High memory usage"
            })

    return alerts


def generate_report():

    processes = get_processes()

    report = {
        "timestamp": datetime.now().isoformat(),
        "total_processes": len(processes),
        "processes": processes,
        "alerts": detect_alerts(processes)
    }

    with open("reports/report.json", "w") as file:
        json.dump(report, file, indent=4)

    return report
