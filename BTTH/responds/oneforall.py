from datetime import datetime
from fastapi import Request
from fastapi.responses import JSONResponse


def custom_response(request: Request, status_code: int, message: str, error, data):
    return JSONResponse(
        status_code=status_code,
        content={
            "statusCode": status_code,
            "message": message,
            "error": error,
            "data": data,
            "path": str(request.url.path),
            "timestamp": datetime.now().isoformat(),
        },
    )
