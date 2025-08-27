import json
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

import os
from pathlib import Path


class SimpleLogger:
    """Simple and independent logger for everything"""
    
    def __init__(self, log_file: str = None, log_type: str = "general"):
        if log_file is None:
            # Default path for logs
            self.log_file = Path("storage/logs") / f"{log_type}.log"
        else:
            self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        self.log_type = log_type
        
    def log(self, data: Dict[str, Any]) -> None:
        """Log data"""
        timestamp = datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            "log_type": self.log_type,
            **data
        }
        
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
        except Exception as e:
            print(f"Logging failed: {e}")
    
    def log_api_call(self, 
                    endpoint: str, 
                    method: str, 
                    input_data: Any, 
                    output_data: Any,
                    user_id: Optional[str] = None,
                    processing_time: Optional[float] = None) -> None:
        """Log API call"""
        self.log({
            "event": "api_call",
            "endpoint": endpoint,
            "method": method,
            "user_id": user_id,
            "input_data": input_data,
            "output_data": output_data,
            "processing_time": processing_time
        })
    
    def log_ai_call(self,
                    model: str,
                    prompt: str,
                    response: str,
                    input_tokens: Optional[int] = None,
                    output_tokens: Optional[int] = None,
                    cost: Optional[float] = None) -> None:
        """Log AI call"""
        self.log({
            "event": "ai_call",
            "model": model,
            "prompt": prompt,
            "response": response,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": cost
        })


# Ready instances for use
api_logger = SimpleLogger(log_type="api_calls")
ai_logger = SimpleLogger(log_type="ai_calls")
general_logger = SimpleLogger(log_type="general")
