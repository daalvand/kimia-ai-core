import json
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.outputs import LLMResult
from config import Config


class SimpleAILogger(BaseCallbackHandler):
    """Simplest logger for AI calls"""
    
    def __init__(self, log_file: str = None):
        if log_file is None:
            config = Config()
            self.log_file = config.LOGS_PATH / "ai_calls.log"
        else:
            self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        
    def log_call(self, data: Dict[str, Any]) -> None:
        """Log data to file"""
        timestamp = datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            **data
        }
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
    
    def on_llm_start(self, serialized: Dict[str, Any], prompts: list[str], **kwargs) -> None:
        """When LLM starts"""
        self.log_call({
            "event": "llm_start",
            "model": serialized.get("name", "unknown"),
            "prompts": prompts,
            "input_tokens": self._estimate_tokens(prompts)
        })
    
    def on_llm_end(self, response: LLMResult, **kwargs) -> None:
        """When LLM ends"""
        outputs = []
        total_tokens = 0
        
        for generation in response.generations:
            for gen in generation:
                if hasattr(gen, 'text'):
                    outputs.append(gen.text)
                    total_tokens += self._estimate_tokens([gen.text])
        
        self.log_call({
            "event": "llm_end",
            "outputs": outputs,
            "output_tokens": total_tokens
        })
    
    def on_llm_error(self, error: str, **kwargs) -> None:
        """When error occurs"""
        self.log_call({
            "event": "llm_error",
            "error": str(error)
        })
    
    def _estimate_tokens(self, texts: list[str]) -> int:
        """Estimate number of tokens (approximate)"""
        total_chars = sum(len(text) for text in texts)
        # Approximately every 4 characters = 1 token
        return total_chars // 4


class APILogger:
    """Simple logger for API calls"""
    
    def __init__(self, log_file: str = None):
        if log_file is None:
            config = Config()
            self.log_file = config.LOGS_PATH / "api_calls.log"
        else:
            self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
    
    def log_api_call(self, 
                    endpoint: str, 
                    method: str, 
                    input_data: Any, 
                    output_data: None,
                    user_id: Optional[str] = None,
                    processing_time: Optional[float] = None) -> None:
        """Log API call"""
        timestamp = datetime.now().isoformat()
        
        log_entry = {
            "timestamp": timestamp,
            "endpoint": endpoint,
            "method": method,
            "user_id": user_id,
            "input_data": input_data,
            "output_data": output_data,
            "processing_time": processing_time
        }
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")


# Ready instances for use
ai_logger = SimpleAILogger()
api_logger = APILogger()
