import json
import time
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional
from contextlib import contextmanager

from config import Config


class RequestLogger:
    """Request logger that keeps logs in memory and writes complete logs at the end"""
    
    def __init__(self, log_file: str = None):
        if log_file is None:
            config = Config()
            self.log_file = config.LOGS_PATH / "complete_requests.log"
        else:
            self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        
        # In-memory storage for active requests
        self._active_requests: Dict[str, Dict[str, Any]] = {}
    
    def start_request(self, 
                     request_id: str = None,
                     endpoint: str = None,
                     method: str = None,
                     user_id: str = None) -> str:
        """Start logging a new request"""
        if request_id is None:
            request_id = str(uuid.uuid4())
        
        self._active_requests[request_id] = {
            "request_id": request_id,
            "timestamp_start": datetime.now().isoformat(),
            "endpoint": endpoint,
            "method": method,
            "user_id": user_id,
            "input_data": {},
            "ai_calls": [],
            "output_data": {},
            "processing_time": None,
            "status": "processing"
        }
        
        return request_id
    
    def add_input_data(self, request_id: str, data: Dict[str, Any]) -> None:
        """Add input data to request log"""
        if request_id in self._active_requests:
            self._active_requests[request_id]["input_data"].update(data)
    
    def add_ai_call(self, 
                    request_id: str,
                    model: str,
                    prompt: str,
                    response: str,
                    input_tokens: Optional[int] = None,
                    output_tokens: Optional[int] = None,
                    cost: Optional[float] = None) -> None:
        """Add AI call information to request log"""
        if request_id in self._active_requests:
            ai_call = {
                "model": model,
                "prompt": prompt,
                "response": response,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cost": cost,
                "timestamp": datetime.now().isoformat()
            }
            self._active_requests[request_id]["ai_calls"].append(ai_call)
    
    def add_output_data(self, request_id: str, data: Dict[str, Any]) -> None:
        """Add output data to request log"""
        if request_id in self._active_requests:
            self._active_requests[request_id]["output_data"].update(data)
    
    def complete_request(self, 
                        request_id: str,
                        status: str = "completed",
                        error_message: str = None) -> None:
        """Complete request and write to log file"""
        if request_id not in self._active_requests:
            return
        
        request_log = self._active_requests[request_id]
        
        # Calculate processing time
        start_time = datetime.fromisoformat(request_log["timestamp_start"])
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()
        
        # Prepare final log entry
        final_log = {
            "timestamp": end_time.isoformat(),
            "request_id": request_id,
            "endpoint": request_log["endpoint"],
            "method": request_log["method"],
            "user_id": request_log["user_id"],
            "status": status,
            "processing_time": round(processing_time, 3),
            "input_data": request_log["input_data"],
            "ai_calls": request_log["ai_calls"],
            "output_data": request_log["output_data"],
            "error_message": error_message,
            "total_ai_calls": len(request_log["ai_calls"]),
            "total_input_tokens": sum(call.get("input_tokens", 0) for call in request_log["ai_calls"]),
            "total_output_tokens": sum(call.get("output_tokens", 0) for call in request_log["ai_calls"]),
            "total_cost": sum(call.get("cost", 0) for call in request_log["ai_calls"])
        }
        
        # Write to log file
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(final_log, ensure_ascii=False) + "\n")
        except Exception as e:
            print(f"Logging failed: {e}")
        
        # Remove from active requests
        del self._active_requests[request_id]
    
    @contextmanager
    def log_request(self, 
                   endpoint: str,
                   method: str,
                   user_id: str = None):
        """Context manager for automatic request logging"""
        request_id = self.start_request(endpoint=endpoint, method=method, user_id=user_id)
        try:
            yield request_id
            self.complete_request(request_id, status="completed")
        except Exception as e:
            self.complete_request(request_id, status="error", error_message=str(e))
            raise


# Global instance
request_logger = RequestLogger()
