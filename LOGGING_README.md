# Advanced Request Logging System for Kimia AI

## What gets logged?

### 1. Complete Request Logging (Recommended)
- **All information in one row per API call**
- Includes: endpoint, method, input/output data, AI details, tokens, cost, performance
- File: `complete_requests.log`

### 2. Separate Logging (Legacy)
- API calls: `api_calls.log`
- AI calls: `ai_calls.log`
- General: `general.log`

## How to use

### For Complete Request Logging (Recommended)
```python
from app.services.logging import request_logger

# Method 1: Manual logging
request_id = request_logger.start_request(
    endpoint="/api/v1/bio",
    method="POST",
    user_id="user_123"
)

# Add input data
request_logger.add_input_data(request_id, {"brand": "TechCorp"})

# Add AI call
request_logger.add_ai_call(
    request_id=request_id,
    model="gpt-4",
    prompt="Generate bio",
    response="TechCorp is...",
    input_tokens=10,
    output_tokens=25,
    cost=0.002
)

# Add output data
request_logger.add_output_data(request_id, {"bios": ["Bio 1", "Bio 2"]})

# Complete request
request_logger.complete_request(request_id, status="completed")

# Method 2: Context manager (easier)
with request_logger.log_request(
    endpoint="/api/v1/test",
    method="POST",
    user_id="user_456"
) as req_id:
    # Add data as needed
    request_logger.add_input_data(req_id, {"key": "value"})
    # Request automatically completed when exiting context
```

### For Separate Logging (Legacy)
No action needed! Everything is automatic.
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

### Complete Request Logging (🎯 Recommended)
- ✅ **All information in one row per API call**
- ✅ Perfect for analytics and monitoring
- ✅ Easy to import to databases (SQLite, PostgreSQL, etc.)
- ✅ Structured data for machine learning
- ✅ Complete audit trail

### General Benefits
- ✅ Simple and practical
- ✅ No unnecessary complexity
- ✅ Uses langchain callbacks
- ✅ Automatic logging
- ✅ Configurable
- ✅ No impact on performance

## Configuration
Log files are stored in the `storage/logs/` folder.

## Example Output

### Complete Request Log (One row per API call)
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "request_id": "uuid-123",
  "endpoint": "/api/v1/bio",
  "method": "POST",
  "user_id": "user_123",
  "status": "completed",
  "processing_time": 2.3,
  "input_data": {"brand_model": {"name": "TechCorp"}},
  "ai_calls": [
    {
      "model": "gpt-4",
      "prompt": "Generate brand bio for TechCorp",
      "response": "TechCorp is a leading technology company...",
      "input_tokens": 15,
      "output_tokens": 45,
      "cost": 0.004,
      "timestamp": "2024-01-01T12:00:00"
    }
  ],
  "output_data": {"bios": ["TechCorp is..."]},
  "error_message": null,
  "total_ai_calls": 1,
  "total_input_tokens": 15,
  "total_output_tokens": 45,
  "total_cost": 0.004
}
```

**Perfect for:**
- 📊 Analytics dashboards
- 💰 Cost tracking
- 🔍 Performance monitoring
- 📈 Usage statistics
- 🗄️ Database import

## File structure

```
storage/
└── logs/
    ├── complete_requests.log  # 🎯 COMPLETE LOGS (Recommended)
    ├── api_calls.log          # API calls log (Legacy)
    ├── ai_calls.log           # AI calls log (Legacy)
    └── general.log            # General log (Legacy)
```

## How to enable

1. **Complete Request Logging**: Automatic with middleware + manual enhancement
2. **API Logging**: Automatic with middleware
3. **AI Logging**: Automatic with langchain callbacks
4. **Manual Logging**: Direct use of loggers

## Practical examples

### In services (Complete Request Logging)
```python
from app.services.logging.request_context import get_current_request_id

# In any service (bio_generator, idea_generator, caption_generator, etc.)
def generate_content(self, input_data: Dict[str, Any]):
    # ... existing code ...
    
    # Get request_id from context and add AI call to log
    request_id = get_current_request_id()
    if request_id:
        from app.services.logging import request_logger
        request_logger.add_ai_call(
            request_id=request_id,
            model=str(input_data.get("ai_model", "unknown")),
            prompt=str(prompt),
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost
        )
```

### In API endpoints (Complete Request Logging)
```python
from app.services.logging import request_logger

# In router
@router.post("/bio")
def create_bio(inputs: BioRequest):
    with request_logger.log_request(
        endpoint="/api/v1/bio",
        method="POST",
        user_id=extract_user_id(request)
    ) as req_id:
        
        # Add input data
        request_logger.add_input_data(req_id, inputs.model_dump())
        
        # Call service (no need to pass request_id - it's automatic!)
        result = bio_service.generate_bio(inputs)
        
        # Add output data
        request_logger.add_output_data(req_id, {"result": result})
        
        return result
```

### Automatic Logging (Recommended)
```python
# No need to modify services! Just use the context manager in routers
# All AI calls are automatically logged when using the middleware
```
