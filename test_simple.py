#!/usr/bin/env python3
"""
Simple test to check if the application can start properly.
"""

def test_import():
    """Test that the main application can be imported."""
    try:
        print("Testing import...")
        from main import app
        print("[OK] Main app imported successfully")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to import main app: {e}")
        return False

def test_config():
    """Test configuration loading."""
    try:
        print("Testing config...")
        from utils.config import OPENAI_API_KEY
        if OPENAI_API_KEY:
            print("[OK] Configuration loaded successfully")
            return True
        else:
            print("[ERROR] OpenAI API key not configured")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to load config: {e}")
        return False

def test_dependencies():
    """Test that all dependencies are available."""
    try:
        print("Testing dependencies...")

        import fastapi
        print("[OK] FastAPI available")

        import uvicorn
        print("[OK] Uvicorn available")

        import openai
        print("[OK] OpenAI available")

        from docx import Document
        print("[OK] python-docx available")

        return True
    except Exception as e:
        print(f"[ERROR] Dependency test failed: {e}")
        return False

if __name__ == "__main__":
    print("Simple Application Test")
    print("=" * 30)

    all_passed = True

    if not test_dependencies():
        all_passed = False

    if not test_config():
        all_passed = False

    if not test_import():
        all_passed = False

    print("\n" + "=" * 30)
    if all_passed:
        print("[SUCCESS] All basic tests passed!")
        print("The application should be able to start.")
    else:
        print("[FAILED] Some basic tests failed.")
        print("Fix the issues before starting the server.")