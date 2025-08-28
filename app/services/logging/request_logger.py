import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional
from contextlib import contextmanager
import logging
from logging.handlers import RotatingFileHandler

from config import Config


class RequestLogger:
    def __init__(self, log_file: str = None, max_bytes: int = 10_000_000, backup_count: int = 5):
        if log_file is None:
            config = Config()
            log_file = config.LOGS_PATH / "complete_requests.log"
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

        self._active_requests: Dict[str, Dict[str, Any]] = {}

        handler = RotatingFileHandler(self.log_file, maxBytes=max_bytes, backupCount=backup_count, encoding="utf-8")
        self.logger = logging.getLogger("request_logger")
        self.logger.setLevel(logging.INFO)
        self.logger.addHandler(handler)

    def start_request(
        self, request_id: str = None, endpoint: str = None, method: str = None, user_id: str = None
    ) -> str:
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
            "status": "processing",
        }
        return request_id

    def add_input_data(self, request_id: str, data: Dict[str, Any]) -> None:
        if request_id in self._active_requests:
            self._active_requests[request_id]["input_data"].update(data)

    def add_ai_call(
        self,
        request_id: str,
        model: str,
        prompt: str,
        response: str,
        input_tokens: Optional[int] = None,
        output_tokens: Optional[int] = None,
        cost: Optional[float] = None,
    ) -> None:
        if request_id in self._active_requests:
            ai_call = {
                "model": model,
                "prompt": prompt,
                "response": response,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cost": cost,
                "timestamp": datetime.now().isoformat(),
            }
            self._active_requests[request_id]["ai_calls"].append(ai_call)

    def add_output_data(self, request_id: str, data: Dict[str, Any]) -> None:
        if request_id in self._active_requests:
            self._active_requests[request_id]["output_data"].update(data)

    def complete_request(self, request_id: str, status: str = "completed", error_message: str = None) -> None:
        if request_id not in self._active_requests:
            return

        request_log = self._active_requests[request_id]
        start_time = datetime.fromisoformat(request_log["timestamp_start"])
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()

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
            "total_cost": sum(call.get("cost", 0) for call in request_log["ai_calls"]),
        }

        self.logger.info(json.dumps(final_log, ensure_ascii=False))
        del self._active_requests[request_id]

    @contextmanager
    def log_request(self, endpoint: str, method: str, user_id: str = None):
        request_id = self.start_request(endpoint=endpoint, method=method, user_id=user_id)
        try:
            yield request_id
            self.complete_request(request_id, status="completed")
        except Exception as e:
            self.complete_request(request_id, status="error", error_message=str(e))
            raise


request_logger = RequestLogger()
