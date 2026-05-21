#!/usr/bin/env python3
"""
Health check script for Anthropic API.
Sends a minimal "ping" message and logs timestamp, response time, and status.
"""

import sys
import time
from datetime import datetime
from anthropic import Anthropic

def health_check():
    """Check if the Anthropic API is reachable."""
    start_time = time.time()
    timestamp = datetime.now().isoformat()

    try:
        client = Anthropic()
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[{"role": "user", "content": "ping"}],
        )

        response_time = time.time() - start_time

        if response.stop_reason == "end_turn":
            print(f"[{timestamp}] Health check: OK (response time: {response_time:.2f}s)")
            return 0
        else:
            print(f"[{timestamp}] Health check: FAILED (unexpected stop reason: {response.stop_reason})")
            return 1

    except Exception as e:
        response_time = time.time() - start_time
        print(f"[{timestamp}] Health check: FAILED (error: {str(e)})")
        return 1

if __name__ == "__main__":
    sys.exit(health_check())
