#!/usr/bin/env python3
"""
Simple demo of the logging system
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.logging import api_logger, ai_logger, general_logger

def demo_simple_logging():
    """Simple demo of logging functionality"""
    
    print("🚀 Simple Logging Demo")
    print("=" * 30)
    
    # Test API logging
    print("📝 Testing API logging...")
    api_logger.log_api_call(
        endpoint="/api/v1/test",
        method="POST",
        input_data={"message": "Hello World"},
        output_data={"status": "success"},
        user_id="demo_user",
        processing_time=0.5
    )
    
    # Test AI logging
    print("🤖 Testing AI logging...")
    ai_logger.log_ai_call(
        model="gpt-4",
        prompt="Generate a simple greeting",
        response="Hello! How can I help you today?",
        input_tokens=10,
        output_tokens=15,
        cost=0.001
    )
    
    # Test general logging
    print("📋 Testing general logging...")
    general_logger.log({
        "event": "demo_completed",
        "message": "All logging tests passed",
        "timestamp": "2024-01-01T12:00:00"
    })
    
    print("\n✅ Simple logging demo completed!")
    print("📁 Check log files in storage/logs/")

if __name__ == "__main__":
    demo_simple_logging()
