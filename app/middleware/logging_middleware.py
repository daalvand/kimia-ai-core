import time
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.services.logging.simple_logger import api_logger


class LoggingMiddleware(BaseHTTPMiddleware):
    """Simple middleware for logging all API calls"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.time()
        
        # Read request body
        body = None
        if request.method in ["POST", "PUT", "PATCH"]:
            try:
                body = await request.body()
                # If JSON, parse it
                if body:
                    import json
                    try:
                        body = json.loads(body.decode())
                    except:
                        body = body.decode()
            except:
                pass
        
        # Execute request
        response = await call_next(request)
        
        # Calculate processing time
        processing_time = time.time() - start_time
        
        # Logging
        try:
            # Only log API calls (not static files)
            if not request.url.path.startswith(("/docs", "/openapi", "/static", "/favicon")):
                api_logger.log_api_call(
                    endpoint=str(request.url.path),
                    method=request.method,
                    input_data={
                        "query_params": dict(request.query_params),
                        "body": body,
                        "headers": dict(request.headers)
                    },
                    output_data={
                        "status_code": response.status_code,
                        "headers": dict(response.headers)
                    },
                    processing_time=round(processing_time, 3)
                )
        except Exception as e:
            # If logging fails, don't break the whole system
            print(f"Logging failed: {e}")
        
        return response
