from fastapi import FastAPI
from middleware.rate_limiter import rate_limiter
from logs.request_logger import get_logs
from utils.csv_exporter import export_logs_to_csv
from fastapi.responses import FileResponse

app = FastAPI()

# Register middleware
app.middleware("http")(rate_limiter)

@app.get("/data")
def protected_api():
    return {"message": "Protected API is working"}

@app.get("/export-logs")
def export_logs():
    logs = get_logs()
    file = export_logs_to_csv(logs)

    if not file:
        return {"message": "No logs available"}

    return FileResponse(
        path=file,
        filename=file,
        media_type="text/csv"
    )
