#!/usr/bin/env python3
"""
Demo of the new request logging system
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.logging import request_logger

def demo_request_logging():
    """Demonstrate the new request logging system"""
    
    print("🚀 New Request Logging System Demo")
    print("=" * 50)
    
    # Method 1: Manual logging
    print("📝 1. Manual request logging...")
    
    request_id = request_logger.start_request(
        endpoint="/api/v1/bio",
        method="POST",
        user_id="user_123"
    )
    
    # Add input data
    request_logger.add_input_data(request_id, {
        "brand_model": {"name": "TechCorp", "industry": "Technology"},
        "language": "en",
        "number": 3
    })
    
    # Add AI call
    request_logger.add_ai_call(
        request_id=request_id,
        model="gpt-4",
        prompt="Generate brand bio for TechCorp",
        response="TechCorp is a leading technology company...",
        input_tokens=12,
        output_tokens=28,
        cost=0.003
    )
    
    # Add output data
    request_logger.add_output_data(request_id, {
        "status": "success",
        "bios": ["Bio 1", "Bio 2", "Bio 3"]
    })
    
    # Complete request
    request_logger.complete_request(request_id, status="completed")
    
    # Method 2: Context manager (easier)
    print("🔄 2. Context manager logging...")
    
    with request_logger.log_request(
        endpoint="/api/v1/commands/writing",
        method="POST",
        user_id="user_456"
    ) as req_id:
        
        # Add input data
        request_logger.add_input_data(req_id, {
            "text": "Hello world",
            "command": "writing"
        })
        
        # Add AI call
        request_logger.add_ai_call(
            request_id=req_id,
            model="gpt-4",
            prompt="Rewrite: Hello world",
            response="Greetings, world!",
            input_tokens=5,
            output_tokens=8,
            cost=0.001
        )
        
        # Add output data
        request_logger.add_output_data(req_id, {
            "result": "Greetings, world!",
            "status": "success"
        })
    
    print("\n✅ Request logging demo completed!")
    print("\n📁 Log file: storage/logs/complete_requests.log")
    print("\n🔍 To view logs:")
    print("   cat storage/logs/complete_requests.log")

if __name__ == "__main__":
    demo_request_logging()
