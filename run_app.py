#!/usr/bin/env python3
"""
Web Email Validator - One Click Launcher
This script sets up and runs the app, then opens it in your browser
"""

import subprocess
import sys
import webbrowser
import time
import os
from pathlib import Path

def print_header():
    print("\n" + "="*50)
    print("  WEB EMAIL VALIDATOR - ONE CLICK LAUNCHER")
    print("="*50 + "\n")

def check_python():
    print("[1/4] Checking Python installation...", end=" ")
    try:
        version = subprocess.check_output([sys.executable, "--version"], text=True).strip()
        print("✓")
        print(f"     {version}")
        return True
    except Exception as e:
        print("✗")
        print(f"ERROR: Python not found! {e}")
        return False

def check_pip():
    print("[2/4] Checking pip...", end=" ")
    try:
        version = subprocess.check_output([sys.executable, "-m", "pip", "--version"], text=True).strip()
        print("✓")
        print(f"     {version}")
        return True
    except Exception as e:
        print("✗")
        print(f"ERROR: pip not found! {e}")
        return False

def install_dependencies():
    print("[3/4] Installing dependencies...", end=" ", flush=True)
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✓")
        print("     Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print("✗")
        print(f"ERROR: Failed to install dependencies: {e}")
        print("Check your internet connection and try again")
        return False

def open_browser():
    print("[4/4] Starting Web Email Validator...", end=" ", flush=True)
    time.sleep(1)
    print("✓")
    print("\n" + "="*50)
    print("  ✓ APP RUNNING - OPENING BROWSER...")
    print("="*50 + "\n")
    print("App URL: http://localhost:5000")
    print("\nPress Ctrl+C in this window to stop the server\n")
    
    # Open browser after a short delay
    time.sleep(2)
    try:
        webbrowser.open('http://localhost:5000')
    except Exception as e:
        print(f"Note: Could not auto-open browser. Visit http://localhost:5000 manually")
        print(f"Error: {e}\n")

def main():
    print_header()
    
    # Check requirements
    if not check_python():
        print("\nPlease install Python from https://www.python.org/downloads/")
        input("Press Enter to exit...")
        return False
    
    print()
    
    if not check_pip():
        print("\nPlease reinstall Python with pip included")
        input("Press Enter to exit...")
        return False
    
    print()
    
    # Install dependencies
    if not install_dependencies():
        print("\nFailed to install dependencies")
        input("Press Enter to exit...")
        return False
    
    print()
    
    # Open browser
    open_browser()
    
    # Run Flask app
    try:
        print("Starting Flask server...\n")
        subprocess.run([sys.executable, "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user ✓")
        return True
    except Exception as e:
        print(f"Error running app: {e}")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\nFatal error: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
