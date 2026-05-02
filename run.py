#!/usr/bin/env python3
"""
Spam Detection - Master Launcher
Auto-detects environment and launches CLI or Streamlit Web App.
Run: python run.py
"""

import os
import sys
import subprocess
import time

# ── CONFIG ──────────────────────────────────────────────────────
VENV_PYTHON = os.path.join("spam_env", "Scripts", "python.exe")
STREAMLIT_CMD = [VENV_PYTHON, "-m", "streamlit", "run", "app.py"]
CLI_CMD = [VENV_PYTHON, "spam_cli.py"]

# ── UTILS ───────────────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     🛡️  SPAM MAIL DETECTION SYSTEM - MASTER LAUNCHER        ║
║                                                              ║
║     Group: Medi Triage  |  Developer: Akbar Ali             ║
║     LinkedIn: AksaNexus7                                     ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

def check_venv():
    """Check if virtual environment exists."""
    if not os.path.exists(VENV_PYTHON):
        print("❌ Virtual environment not found!")
        print("   Run: python -m venv spam_env")
        print("   Then: spam_env\\Scripts\\python.exe -m pip install -r requirements.txt")
        sys.exit(1)

def run_cli():
    """Launch interactive CLI mode."""
    clear()
    print_banner()
    print("🚀 Starting CLI Mode...\n")
    time.sleep(0.5)
    subprocess.run(CLI_CMD)

def run_web():
    """Launch Streamlit web app."""
    clear()
    print_banner()
    print("🌐 Starting Web App...")
    print("   Local URL: http://localhost:8501")
    print("   Press Ctrl+C to stop\n")
    time.sleep(1)
    try:
        subprocess.run(STREAMLIT_CMD)
    except KeyboardInterrupt:
        print("\n👋 Web App stopped.")

def run_quick_test():
    """Run a quick spam prediction test."""
    clear()
    print_banner()
    print("🧪 Running Quick Test...\n")
    test_messages = [
        ("Congratulations! You've won a FREE iPhone. Click here to claim now!", "Expected: SPAM"),
        ("Hey, are we still meeting for lunch tomorrow?", "Expected: HAM"),
        ("URGENT: Your account has been compromised. Reset password immediately.", "Expected: SPAM"),
    ]
    for msg, expected in test_messages:
        print(f"Message: {msg}")
        print(f"{expected}")
        result = subprocess.run(
            [VENV_PYTHON, "spam_cli.py", "-m", msg],
            capture_output=True, text=True
        )
        print(result.stdout)
        print("-" * 60)
    input("\nPress Enter to return to menu...")

# ── MAIN MENU ───────────────────────────────────────────────────
def main():
    check_venv()

    while True:
        clear()
        print_banner()
        print("Choose an option:\n")
        print("   [1] 🔍 CLI Mode       - Interactive terminal predictor")
        print("   [2] 🌐 Web App        - Streamlit browser interface")
        print("   [3] 🧪 Quick Test     - Run sample predictions")
        print("   [4] ❌ Exit           - Quit launcher\n")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            run_cli()
        elif choice == "2":
            run_web()
        elif choice == "3":
            run_quick_test()
        elif choice == "4":
            clear()
            print("👋 Goodbye!\n")
            sys.exit(0)
        else:
            print("\n⚠️ Invalid choice. Press Enter to try again...")
            input()

if __name__ == "__main__":
    main()

