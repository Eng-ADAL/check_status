# Status Checker

A simple Dockerised Python app that checks a website's HTTP status and logs it into PostgreSQL.

# Check Status Utility

A lightweight Python utility to check service availability or system status, packaged for easy use with Docker.

## 🧩 Contents

* `check_status.py` – main script that performs status checks and prints the result to the console
* `Dockerfile` – container setup for running the script in a clean, reproducible environment

## 🚀 Usage

### Run Locally

```bash
python3 check_status.py
# Need to set PostgreSQL database
```

### Run with Docker

Build the image:

```bash
docker build -t check-status .
```

Run the container:

```bash
docker run --rm check-status
```

## ⚙️ Requirements

* Python 3.8+
* Docker (optional, for containerised execution)

## 🧠 Notes

This project is a simple example of containerising a Python utility for portability and reproducibility.
Feel free to extend the script to include health checks, API requests, or automated alerts.

