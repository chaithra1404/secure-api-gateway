# logs/request_logger.py

from datetime import datetime

# In-memory log storage
request_logs = []

def log_request(user_id, status, reason):
    request_logs.append({
        "timestamp": datetime.now().isoformat(),
        "user_id": user_id,
        "status": status,
        "reason": reason
    })

def get_logs():
    return request_logs
