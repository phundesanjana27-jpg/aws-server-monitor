# AWS Server Monitoring System

A Python Flask-based application for monitoring server CPU and memory usage, hosted on an AWS EC2 instance.

## Project Overview

This project provides a simple web dashboard that displays server resource usage. It uses Python's `psutil` library to collect CPU and RAM usage and Flask to display the results in a browser.

## Features

- CPU usage monitoring
- RAM usage monitoring
- Web-based server status page
- AWS EC2 deployment configuration
- Linux server management
- Automated deployment workflow using GitHub Actions and SSH (configured; deployment testing pending)

## Technologies Used

- Python
- Flask
- psutil
- AWS EC2
- Linux (Ubuntu)
- Docker
- Git and GitHub
- GitHub Actions

## Project Structure

```text
aws-server-monitor/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── .gitignore
├── README.md
├── app.py
└── requirements.txt
```

## How It Works

1. The Flask application runs on a server.
2. When a user opens the application, `psutil` collects CPU and RAM usage.
3. Flask displays the collected information on a web page.
4. GitHub Actions is configured to connect to EC2 through SSH and rebuild and run the Docker container after a push to the `main` branch.

## Run Locally

1. Clone the repository:

```bash
git clone https://github.com/phundesanjana27-jpg/aws-server-monitor.git
```

2. Open the project directory:

```bash
cd aws-server-monitor
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open in your browser:

```text
http://127.0.0.1:5000
```

## Author

Sanjana Phunde
