from datetime import datetime

def current_time_seconds():
    """
    Returns current time in seconds.
    Used to compare request time windows.
    """
    return int(datetime.now().timestamp())
