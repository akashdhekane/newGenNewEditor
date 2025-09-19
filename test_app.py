#!/usr/bin/env python3
"""
Test script for the News Document Processor application.
Run this after setting up your .env file with OPENAI_API_KEY.
"""

import os
import sys

def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")

    try:
        from fastapi import FastAPI
        print("[OK] FastAPI import successful")

        from services.document_processor import DocumentProcessor
        print("[OK] DocumentProcessor import successful")

        from services.openai_service import OpenAIService
        print("[OK] OpenAIService import successful")

        from routes.upload import upload_router
        print("[OK] Upload router import successful")

        from utils.validators import validate_docx_file
        print("[OK] Validators import successful")

        from utils.logger import setup_logging
        print("[OK] Logger setup import successful")

        return True

    except Exception as e:
        print(f"[ERROR] Import failed: {e}")
        return False

def test_config():
    """Test configuration."""
    print("\nTesting configuration...")

    try:
        from utils.config import OPENAI_API_KEY
        if OPENAI_API_KEY:
            print("[OK] OpenAI API key configured")
            return True
        else:
            print("[ERROR] OpenAI API key not set")
            return False
    except Exception as e:
        print(f"[ERROR] Config test failed: {e}")
        return False

def test_directory_structure():
    """Test that required directories exist."""
    print("\nTesting directory structure...")

    required_dirs = ["routes", "services", "utils", "static"]
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"[OK] {directory}/ directory exists")
        else:
            print(f"[ERROR] {directory}/ directory missing")
            return False

    return True

def main():
    """Run all tests."""
    print("News Document Processor - Test Suite")
    print("=" * 40)

    all_tests_passed = True

    # Test directory structure
    if not test_directory_structure():
        all_tests_passed = False

    # Test imports
    if not test_imports():
        all_tests_passed = False

    # Test config (will fail without .env file)
    if not test_config():
        print("\nNote: Create .env file with OPENAI_API_KEY to complete setup")
        all_tests_passed = False

    print("\n" + "=" * 40)
    if all_tests_passed:
        print("[SUCCESS] All tests passed! Application is ready to run.")
        print("\nTo start the server:")
        print("  python main.py")
    else:
        print("[FAILED] Some tests failed. Please check the errors above.")
        print("\nNext steps:")
        print("1. Create .env file with your OPENAI_API_KEY")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Run tests again: python test_app.py")

if __name__ == "__main__":
    main()