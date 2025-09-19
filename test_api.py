#!/usr/bin/env python3
"""
Simple API test script for the News Document Processor.
"""

import requests
import time

def test_health_endpoint():
    """Test the health endpoint."""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("[OK] Health endpoint working")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"[ERROR] Health endpoint failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Health endpoint failed: {e}")
        return False

def test_root_endpoint():
    """Test the root endpoint."""
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("[OK] Root endpoint working")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"[ERROR] Root endpoint failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Root endpoint failed: {e}")
        return False

def main():
    print("API Test Suite")
    print("=" * 30)

    # Wait a moment for server to fully start
    print("Waiting for server to start...")
    time.sleep(2)

    all_passed = True

    if not test_health_endpoint():
        all_passed = False

    if not test_root_endpoint():
        all_passed = False

    print("\n" + "=" * 30)
    if all_passed:
        print("[SUCCESS] All API tests passed!")
        print("\nThe server is ready to accept file uploads at:")
        print("POST http://localhost:8000/api/upload")
    else:
        print("[FAILED] Some tests failed. Check server logs.")

if __name__ == "__main__":
    main()