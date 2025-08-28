#!/usr/bin/env python3
"""
Demo of the complete logging system with execute_command
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.logging import request_logger
from app.services.execute_command import ExecuteCommand

def demo_complete_system():
    """Demonstrate the complete logging system"""
    
    print("🚀 Complete Logging System Demo with ExecuteCommand")
    print("=" * 60)
    
    # Simulate a complete API request flow
    print("📝 1. Simulating complete API request flow...")
    
    with request_logger.log_request(
        endpoint="/api/v1/commands/writing",
        method="POST",
        user_id="demo_user_123"
    ) as request_id:
        
        # Simulate input data
        input_data = {
            "text": "Hello world, this is a test message",
            "number": 3,
            "ai_model": "openai_gpt_4o_mini",
            "refine": "",
            "post_length": "medium",
            "post_emojis": False,
            "post_hashtags": True,
            "post_language": "english",
            "post_platform": "twitter"
        }
        
        # Add input data to log
        request_logger.add_input_data(request_id, input_data)
        
        print(f"   ✅ Added input data for request: {request_id}")
        
        # Simulate AI call through execute_command
        try:
            # Create execute command instance
            executor = ExecuteCommand()
            
            # Execute command with request_id (using hashtags which doesn't need type)
            result = executor.execute_command("hashtags", input_data)
            
            print(f"   🤖 AI call completed with {len(result.data)} outputs")
            
            # Add output data to log
            billing_info = result.meta.get("billing_info", {})
            if hasattr(billing_info, 'model_dump'):
                billing_info = billing_info.model_dump()
            
            request_logger.add_output_data(request_id, {
                "status": "success",
                "result_count": len(result.data),
                "billing_info": billing_info,
                "ai_model": input_data.get("ai_model")
            })
            
            print(f"   📊 Added output data to log")
            
        except Exception as e:
            print(f"   ❌ Error during execution: {e}")
            # Log error
            request_logger.add_output_data(request_id, {
                "status": "error",
                "error": str(e)
            })
    
    print("\n✅ Complete system demo finished!")
    print("\n📁 Log file: storage/logs/complete_requests.log")
    print("\n🔍 To view the complete log:")
    print("   cat storage/logs/complete_requests.log")
    
    print("\n🎯 What was logged:")
    print("   • Request start with input data")
    print("   • AI call details (model, prompt, response, tokens, cost)")
    print("   • Output data with results")
    print("   • Complete request summary")

if __name__ == "__main__":
    demo_complete_system()
