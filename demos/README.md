# Demo Files for Kimia AI Logging System

This folder contains demonstration files for the logging system.

## Files

### 1. `demo_logging.py`
Basic demonstration of the simple logging system.

### 2. `demo_request_logging.py`
Demonstration of the new request logging system with context manager.

### 3. `demo_complete_system.py`
Complete demonstration showing the full logging system with execute_command integration.

## Usage

```bash
# Run basic logging demo
python demos/demo_logging.py

# Run request logging demo
python demos/demo_request_logging.py

# Run complete system demo
python demos/demo_complete_system.py
```

## What Each Demo Shows

- **demo_logging.py**: Simple API and AI call logging
- **demo_request_logging.py**: Request context and memory-based logging
- **demo_complete_system.py**: Full integration with execute_command service

## Expected Output

Each demo will create log files in `storage/logs/`:
- `api_calls.log` - Simple API logs
- `ai_calls.log` - Simple AI logs  
- `complete_requests.log` - Complete request logs (recommended)
- `general.log` - General logs
