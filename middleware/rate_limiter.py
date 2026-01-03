import time
from fastapi import Request
from fastapi.responses import JSONResponse
from logs.request_logger import log_request

MAX_REQUESTS = 5
WINDOW_SIZE = 60  # seconds

# Stores timestamps per user
request_times = {}

async def rate_limiter(request: Request, call_next):
    user_id = request.headers.get("user-id")
    current_time = time.time()

    # ❌ Case 1: Missing user-id header
    if not user_id:
        log_request(
            user_id="UNKNOWN",
            status="BLOCKED",
            reason="HEADER_MISSING"
        )
        return JSONResponse(
            status_code=400,
            content={"error": "user-id header missing"}
        )

    # Initialize user record if not present
    if user_id not in request_times:
        request_times[user_id] = []

    # 🧹 Sliding window cleanup
    request_times[user_id] = [
        t for t in request_times[user_id]
        if current_time - t < WINDOW_SIZE
    ]

    # ❌ Case 2: Rate limit exceeded
    if len(request_times[user_id]) >= MAX_REQUESTS:
        log_request(
            user_id=user_id,
            status="BLOCKED",
            reason="RATE_LIMIT_EXCEEDED"
        )
        return JSONResponse(
            status_code=429,
            content={"error": "Rate limit exceeded. Try later."}
        )

    # ✅ Case 3: Allowed request
    request_times[user_id].append(current_time)
    log_request(
        user_id=user_id,
        status="ALLOWED",
        reason="OK"
    )

    response = await call_next(request)
    return response
