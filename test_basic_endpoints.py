#!/usr/bin/env python3
"""
Test basic endpoints without external dependencies.
"""

import requests
import json
from time import sleep

def test_endpoint(url, method="GET", timeout=10):
    """Test an endpoint with error handling."""
    try:
        print(f"Testing {method} {url}")

        if method == "GET":
            response = requests.get(url, timeout=timeout)
        else:
            response = requests.request(method, url, timeout=timeout)

        print(f"  Status: {response.status_code}")
        print(f"  Response time: {response.elapsed.total_seconds():.2f}s")

        if response.headers.get('content-type', '').startswith('application/json'):
            print(f"  Response: {response.json()}")
        else:
            content = response.text[:100]
            print(f"  Content preview: {content}...")

        return response.status_code == 200

    except requests.exceptions.Timeout:
        print(f"  [TIMEOUT] Request timed out after {timeout}s")
        return False
    except requests.exceptions.ConnectionError:
        print(f"  [CONNECTION ERROR] Could not connect to server")
        return False
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def main():
    print("Basic Endpoint Testing")
    print("=" * 40)

    # Test both possible addresses
    base_urls = [
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://0.0.0.0:8000"
    ]

    endpoints = [
        "/health",
        "/"
    ]

    print("Waiting a moment for server to be ready...")
    sleep(2)

    for base_url in base_urls:
        print(f"\nTrying base URL: {base_url}")
        success_count = 0

        for endpoint in endpoints:
            url = base_url + endpoint
            if test_endpoint(url, timeout=5):
                success_count += 1

        if success_count == len(endpoints):
            print(f"[SUCCESS] All endpoints working with {base_url}")
            print(f"\nYour Postman collection should use: {base_url}")
            return
        elif success_count > 0:
            print(f"[PARTIAL] Some endpoints working with {base_url}")
        else:
            print(f"[FAILED] No endpoints working with {base_url}")

    print("\n[FAILED] Could not connect to server on any address.")
    print("Make sure your server is running with: python main.py")

if __name__ == "__main__":
    main()