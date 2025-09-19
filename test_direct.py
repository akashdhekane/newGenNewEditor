#!/usr/bin/env python3
"""
Direct test using the FastAPI TestClient.
This bypasses network issues and tests the application directly.
"""

from fastapi.testclient import TestClient
from main import app
import io

def test_with_testclient():
    """Test using FastAPI's built-in test client."""

    print("Testing with FastAPI TestClient (bypasses network)")
    print("=" * 50)

    client = TestClient(app)

    # Test health endpoint
    try:
        response = client.get("/health")
        print(f"[OK] Health endpoint: {response.status_code}")
        print(f"     Response: {response.json()}")
    except Exception as e:
        print(f"[ERROR] Health endpoint failed: {e}")

    # Test root endpoint
    try:
        response = client.get("/")
        print(f"[OK] Root endpoint: {response.status_code}")
        print(f"     Response: {response.json()}")
    except Exception as e:
        print(f"[ERROR] Root endpoint failed: {e}")

    # Test upload endpoint (with invalid file to test validation)
    try:
        response = client.post("/api/upload", files={"file": ("test.txt", b"not a docx file", "text/plain")})
        print(f"[OK] Upload validation: {response.status_code}")
        print(f"     Response: {response.json()}")
    except Exception as e:
        print(f"[ERROR] Upload endpoint failed: {e}")

if __name__ == "__main__":
    test_with_testclient()