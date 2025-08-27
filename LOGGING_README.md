# Simple Logging System for Kimia AI

## What gets logged?

### 1. API Calls (Automatic)
- All API calls are logged automatically
- Includes: endpoint, method, input data, output data, processing time
- File: `api_calls.log`

### 2. AI Calls (Automatic)
- All AI calls are logged automatically
- Includes: model, prompts, input and output tokens
- File: `ai_calls.log`

## How to use

### For API Calls
No action needed! Everything is automatic.

### For AI Calls
No action needed! Everything is automatic.

### For manual logging
```python
from app.services.logging import api_logger, ai_logger

# Manual API call logging
api_logger.log_api_call(
    endpoint="/api/v1/test",
    method="POST",
    input_data={"key": "value"},
    output_data={"result": "success"},
    user_id="user123",
    processing_time=0.5
)

# Manual AI call logging
ai_logger.log_call({
    "event": "custom_ai_call",
    "model": "gpt-4",
    "prompt": "Hello AI",
    "response": "Hello Human!"
})
```

## فایل‌های لاگ

### api_calls.log
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "endpoint": "/api/v1/bio",
  "method": "POST",
  "user_id": null,
  "input_data": {
    "query_params": {},
    "body": {"brand_model": {...}},
    "headers": {...}
  },
  "output_data": {
    "status_code": 200,
    "headers": {...}
  },
  "processing_time": 1.234
}
```

### ai_calls.log
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "event": "llm_start",
  "model": "openai/gpt-4",
  "prompts": ["Generate a bio..."],
  "input_tokens": 25
}
```

## Benefits
- ✅ Simple and practical
- ✅ No unnecessary complexity
- ✅ Uses langchain callbacks
- ✅ Automatic logging
- ✅ Configurable
- ✅ No impact on performance

## Configuration
Log files are stored in the `storage/logs/` folder.

## File structure

```
storage/
└── logs/
    ├── api_calls.log      # API calls log
    ├── ai_calls.log       # AI calls log
    └── general.log        # General log
```

## How to enable

1. **API Logging**: Automatic with middleware
2. **AI Logging**: Automatic with langchain callbacks
3. **Manual Logging**: Direct use of loggers

## Practical examples

### In services
```python
from app.services.logging import ai_logger

# In bio_generator service
ai_logger.log_ai_call(
    model="gpt-4",
    prompt=prompt,
    response=response.content,
    input_tokens=usage.input_tokens,
    output_tokens=usage.output_tokens,
    cost=usage.total_cost
)
```

### In API endpoints
```python
from app.services.logging import api_logger

# In router
api_logger.log_api_call(
    endpoint="/api/v1/bio",
    method="POST", 
    input_data=request_data,
    output_data=response_data,
    user_id=user_id,
    processing_time=processing_time
)
```
