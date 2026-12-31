# WEBSITE-KEEP-ALIVE

**Automated Website Keep-Alive Monitoring Using Python, uv and GitHub Actions**

**GitHub:** [WEBSITE-KEEP-ALIVE](https://github.com/maheshmsgowda58/WEBSITE-KEEP-ALIVE)

**Portfolio:** [Mahesh M S](https://mahesh-ms.bolt.host)

---

## Overview

WEBSITE-KEEP-ALIVE is a lightweight Python automation project that periodically sends HTTP GET requests to configured website URLs to monitor their availability.

It uses **GitHub Actions** to execute automatically every three hours, providing eight scheduled executions per day without requiring a continuously running local machine.

Website URLs are maintained in one centralized configuration file, making it easy to add, remove, or update monitored websites.

## Features

- Automated website checks every 3 hours.
- Eight scheduled executions per day.
- Centralized website URL configuration.
- HTTP response status monitoring.
- Response-time measurement.
- Configurable request timeout.
- Connection and HTTP error handling.
- Timestamped execution logs.
- GitHub Actions workflow automation.
- Manual workflow execution support.
- Execution log artifacts retained for 7 days.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Package Manager | uv |
| HTTP Requests | Requests |
| Environment Configuration | python-dotenv |
| Automation | GitHub Actions |
| Version Control | Git and GitHub |

## Project Structure

```text
WEBSITE-KEEP-ALIVE/
│
├── .github/
│   └── workflows/
│       └── keep_alive.yml
│
├── config/
│   ├── __init__.py
│   └── websites.py
│
├── logs/                     # Generated at runtime
│   └── keep_alive.log
│
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## How It Works

1. Website URLs are loaded from `config/websites.py`.
2. The Python application sends HTTP GET requests to each configured URL.
3. HTTP status codes and response times are recorded.
4. Failed requests and connection errors are logged.
5. An execution summary reports successful and failed checks.
6. GitHub Actions runs the process automatically every three hours.
7. Execution logs are uploaded as GitHub Actions artifacts.

## Configuration

Add or remove website URLs in:

`config/websites.py`

Example:

```python
WEBSITES = [
    "https://your-website-1.com",
    "https://your-website-2.com",
    "https://your-website-3.com",
]
```

Replace the example URLs with your deployed application URLs.

## Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/maheshmsgowda58/WEBSITE-KEEP-ALIVE.git

cd WEBSITE-KEEP-ALIVE
```

### 2. Create a Virtual Environment

```bash
uv venv --python 3.12
```

Activate it in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Run the Application

```bash
uv run python main.py
```

## Automation Schedule

GitHub Actions executes the workflow every three hours using UTC-based cron scheduling.

| Execution | Time (IST) |
|---|---|
| 1 | 06:00 AM |
| 2 | 09:00 AM |
| 3 | 12:00 PM |
| 4 | 03:00 PM |
| 5 | 06:00 PM |
| 6 | 09:00 PM |
| 7 | 12:00 AM |
| 8 | 03:00 AM |

**Cron expression:**

```yaml
- cron: "30 0,3,6,9,12,15,18,21 * * *"
```

The workflow also supports manual execution through the GitHub Actions interface.

*Note: GitHub Actions scheduled workflows may start later than their scheduled time.*

## Logs and Monitoring

Execution logs are stored locally at:

```text
logs/keep_alive.log
```

Each execution records:

- Execution timestamp (UTC).
- Website URL.
- HTTP response status.
- Request response time.
- Connection or request errors.
- Total successful and failed checks.

GitHub Actions uploads the log file as an artifact after each workflow run. Artifacts are retained for seven days.

## GitHub Actions

Workflow configuration:

```text
.github/workflows/keep_alive.yml
```

To execute manually:

1. Open the GitHub repository.
2. Navigate to the **Actions** tab.
3. Select **Website Keep-Alive Automation**.
4. Click **Run workflow**.

## Important Note

This project periodically sends HTTP requests to configured websites to monitor availability and generate activity.

However, automated requests do not guarantee that a website will remain awake or prevent it from sleeping. Hosting providers may enforce their own inactivity policies, usage limits, and terms of service.

Use this automation in accordance with the respective hosting provider's policies.

## Repository

**GitHub:** [https://github.com/maheshmsgowda58/WEBSITE-KEEP-ALIVE](https://github.com/maheshmsgowda58/WEBSITE-KEEP-ALIVE)

**Portfolio:** [https://mahesh-ms.bolt.host](https://mahesh-ms.bolt.host)

---

**Developed using Python, uv and GitHub Actions.**