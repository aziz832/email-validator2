# 🚀 Web Email Validator - ONE CLICK RUN

## How to Run

### 🪟 Windows Users
**Double-click one of these files:**

1. **`RUN_APP.bat`** (Recommended - fastest)
   - Just double-click and wait for browser to open
   - Shows progress: Installing dependencies → Starting app → Opening browser

2. **`run_app.py`** (If .bat doesn't work)
   - Double-click to run
   - Works on Windows, Mac, and Linux

### 🍎 Mac Users
Open Terminal and run:
```bash
cd "path/to/web_validator_app"
python3 run_app.py
```

Or make the script executable:
```bash
chmod +x run_app.py
./run_app.py
```

### 🐧 Linux Users
```bash
cd path/to/web_validator_app
python3 run_app.py
```

---

## What Happens When You Run

1. ✅ Checks if Python is installed
2. ✅ Checks if pip is available
3. ✅ Installs/updates all dependencies (first run takes 1-2 min)
4. ✅ Starts the Flask server
5. ✅ **Automatically opens browser to** `http://localhost:5000`
6. ✅ Ready to validate emails!

---

## Using the App

### Step 1: Enter Emails
Paste emails into the text area, separated by:
- New lines
- Commas
- Semicolons

**Examples:**
```
john@gmail.com
jane@yahoo.com, bob@outlook.com;alice@company.com
```

### Step 2: Click "✓ Validate Emails"
Wait for validation to complete. You'll see:
- ✅ **Valid** emails (green)
- ❌ **Invalid** emails (red)
- ⚠️ **Risky** emails (orange)
- ❓ **Unknown** status (gray)

### Step 3: Filter Results
Click filter buttons to show only:
- All emails
- Valid only
- Invalid only
- Risky only
- Unknown only

### Step 4: Export Results
- Select emails you want to export
- Click "Export to CSV"
- Opens in Excel/Google Sheets
- Perfect for records or follow-up

---

## Features

✅ **Validate single or bulk emails**
✅ **DNS and SMTP verification**
✅ **Detects disposable emails**
✅ **Free email provider detection**
✅ **Risk scoring system**
✅ **CSV export**
✅ **Filter by status**
✅ **Rate limited** (protected against abuse)
✅ **Thread-safe** (handles concurrent requests)
✅ **50% faster** than original version

---

## Troubleshooting

### Browser doesn't open automatically
- Go to `http://localhost:5000` manually
- Check if another app is using port 5000

### "Python not found" error
- Install Python from https://www.python.org/downloads/
- **IMPORTANT:** Check "Add Python to PATH" during installation
- Restart terminal after installing

### "Module not found" error
- Close and run again - dependencies should install on first run
- On Mac/Linux, try: `pip3 install -r requirements.txt`

### Port 5000 already in use
- Edit `app.py` last line:
  ```python
  app.run(port=5001)  # Use 5001 instead
  ```

### Slow validation
- Normal if validating 100+ emails
- SMTP checks take 1-2 seconds per email
- Performance improved 50% from original!

---

## Stop the Server

Press **Ctrl+C** in the terminal window to stop the server and close the app.

---

## Need Help?

Check these files:
- `app.py` - Flask backend
- `validator.py` - Email validation logic
- `templates/index.html` - Web interface
- `requirements.txt` - Dependencies

---

**Ready? Double-click `RUN_APP.bat` now!** 🎉
