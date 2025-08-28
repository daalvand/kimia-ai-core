#!/usr/bin/env python3
"""
نمایش سیستم لاگینگ Kimia AI
"""

import time
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.logging import api_logger, ai_logger, general_logger

def demo_logging():
    """Demonstrate logging capabilities"""
    
    print("🚀 Kimia AI Logging System Demo")
    print("=" * 50)
    
    # 1. Log API call
    print("📝 1. Logging API call...")
    api_logger.log_api_call(
        endpoint="/api/v1/bio",
        method="POST",
        input_data={
            "brand_model": {"name": "TechCorp", "industry": "Technology"},
            "language": "fa",
            "number": 3
        },
        output_data={
            "status": "success",
            "bios": ["Bio 1", "Bio 2", "Bio 3"]
        },
        user_id="user_123",
        processing_time=2.1
    )
    
    # 2. Log AI call
    print("🤖 2. Logging AI call...")
    ai_logger.log_ai_call(
        model="gpt-4",
        prompt="Generate a brand bio for a tech company called TechCorp",
        response="TechCorp is a leading technology company...",
        input_tokens=12,
        output_tokens=28,
        cost=0.003
    )
    
    # 3. General log
    print("📋 3. General logging...")
    general_logger.log({
        "event": "user_login",
        "user_id": "user_123",
        "timestamp": time.time(),
        "ip_address": "192.168.1.100",
        "user_agent": "Mozilla/5.0..."
    })
    
    # 4. Error log
    print("❌ 4. Error logging...")
    general_logger.log({
        "event": "error",
        "error_type": "validation_error",
        "message": "Invalid input format",
        "details": {"field": "email", "value": "invalid-email"}
    })
    
    print("\n✅ Logging demo completed!")
    print("\n📁 Log files:")
    print("   • storage/logs/api_calls.log")
    print("   • storage/logs/ai_calls.log") 
    print("   • storage/logs/general.log")
    
    print("\n🔍 To view logs:")
    print("   cat storage/logs/api_calls.log")
    print("   cat storage/logs/ai_calls.log")
    print("   cat storage/logs/general.log")

if __name__ == "__main__":
    demo_logging()
