#!/usr/bin/env python3
import subprocess
import sys
from datetime import datetime
import time

# Install anthropic if needed
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "anthropic"], check=False)

from anthropic import Anthropic

def health_check():
    timestamp = datetime.utcnow().isoformat() + "Z"
    start_time = time.time()

    try:
        client = Anthropic()
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time
        status = "OK"
        output = f"[{timestamp}] Health check: {status} ({response_time:.3f}s)"

    except Exception as e:
        response_time = time.time() - start_time
        status = "FAILED"
        output = f"[{timestamp}] Health check: {status} ({response_time:.3f}s) - {str(e)}"

    print(output)
    return status == "OK"

if __name__ == "__main__":
    success = health_check()
    sys.exit(0 if success else 1)
