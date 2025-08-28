import time
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.services.logging.request_logger import request_logger
from app.services.logging.request_context import set_current_request_id, clear_current_request_id


class LoggingMiddleware(BaseHTTPMiddleware):
    """Simple middleware for logging all API calls"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Only log API calls (not static files)
        if request.url.path.startswith(("/docs", "/openapi", "/static", "/favicon")):
            return await call_next(request)
        
        # Start request logging
        request_id = request_logger.start_request(
            endpoint=str(request.url.path),
            method=request.method,
            user_id=None  # Extract from headers if available
        )
        
        # Set request_id in context for services to access
        set_current_request_id(request_id)
        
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
        
        # Add input data to log
        request_logger.add_input_data(request_id, {
            "query_params": dict(request.query_params),
            "body": body,
            "headers": dict(request.headers)
        })
        
        try:
            # Execute request
            response = await call_next(request)
            
            # Add output data to log
            request_logger.add_output_data(request_id, {
                "status_code": response.status_code,
                "headers": dict(response.headers)
            })
            
            # Complete request successfully
            request_logger.complete_request(request_id, status="completed")
            
            return response
            
        except Exception as e:
            # Complete request with error
            request_logger.complete_request(request_id, status="error", error_message=str(e))
            raise
        finally:
            # Clear request_id from context
            clear_current_request_id()
