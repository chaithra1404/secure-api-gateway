\# Secure API Gateway with Rate Limiting



\## Overview

This project implements a secure API gateway using FastAPI with per-user rate limiting and audit logging.



\## Features

\- Rate limiting (5 requests per minute per user)

\- Sliding window algorithm

\- Middleware-based security

\- Audit logging

\- CSV export of logs



\## Tech Stack

\- Python

\- FastAPI

\- Uvicorn



\## Project Structure

secure\_api\_gateway/

├── main.py

├── middleware/

│ └── rate\_limiter.py

├── logs/

│ └── request\_logger.py

├── utils/

│ └── csv\_exporter.py

├── requirements.md

├── README.md





\## How It Works

1\. Requests pass through a rate-limiting middleware.

2\. Middleware validates the `user-id` header.

3\. Requests beyond the limit are blocked.

4\. All requests are logged.

5\. Logs can be exported as a CSV file.



\## Running the Project

```bash

uvicorn main:app --reload



GET /data

Header: user-id



GET /export-logs





