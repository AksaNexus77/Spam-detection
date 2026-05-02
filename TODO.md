# Spam Detection Project - Setup & Auto-Run TODO

## Plan Steps:
1. [x] Recreate virtual environment: `python -m venv spam_env`
2. [x] Install dependencies: `pip install -r requirements.txt`
3. [x] Test CLI: `python spam_cli.py`
4. [x] Test Streamlit: `streamlit run app.py`
5. [x] Create `run.py` - Master launcher with menu (CLI / Web App / Quick Test)
6. [x] Create `auto_run.bat` - Double-click auto-launcher
7. [x] Final verification - both modes work

## How to Run

### Option 1: Double-Click Auto-Run (Easiest)
Double-click `auto_run.bat` — it automatically:
- Checks/creates the virtual environment
- Installs dependencies (if missing)
- Shows the interactive menu

### Option 2: Run Master Launcher
```bash
spam_env\Scripts\python.exe run.py
```

### Option 3: Run CLI Directly
```bash
spam_env\Scripts\python.exe spam_cli.py -m "your message here"
spam_env\Scripts\python.exe spam_cli.py -f file.txt
spam_env\Scripts\python.exe spam_cli.py       # interactive mode
```

### Option 4: Run Web App Directly
```bash
spam_env\Scripts\python.exe -m streamlit run app.py
```

## Files Created/Updated
- `run.py` — Master launcher with menu
- `auto_run.bat` — Double-click Windows launcher
- `spam_env/` — Virtual environment (with all deps installed)
- `TODO.md` — This file

## Current Status: ✅ Complete

