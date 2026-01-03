\# Project Requirements



\## Project Title

Secure API Gateway with Rate Limiting and Audit Logging



\## Problem Statement

APIs can be misused when users send too many requests, causing performance issues or denial of service.



\## Objective

To build a secure API gateway that limits requests per user and logs all activity.



\## Functional Requirements

\- Accept requests with a `user-id` header

\- Allow only 5 requests per user per minute

\- Block requests exceeding the limit

\- Reject requests without `user-id`

\- Log all requests

\- Export logs as CSV



\## Non-Functional Requirements

\- Fast and lightweight

\- In-memory sliding window rate limiter

\- Modular code structure



\## Expected Output

\- JSON API responses

\- CSV file with request logs



