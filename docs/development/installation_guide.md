# VeriMedia Forensics — Installation, Local Setup & Operation Guide
**Operating System Target:** Windows 10 / Windows 11 / Linux / macOS  
**Default Local Port:** `http://localhost:8000`

---

## 1. Prerequisites & Dependencies

* **Python:** Python 3.10+ (Tested & verified on Python 3.11.6 64-bit).
* **Storage:** Minimum 500 MB free space (Recommended on Drive `D:\`).
* **RAM:** Minimum 4 GB RAM (Engine operates smoothly on 8 GB systems).

---

## 2. Quick 1-Click Launch (Windows)

Simply double-click the included batch launcher:
```text
D:\hmm\verimedia_platform\start_platform.bat
```
This automatically boots the FastAPI backend with auto-reload and hosts the web app.

---

## 3. Manual Terminal Startup (Step-by-Step)

```powershell
# 1. Open PowerShell or Command Prompt
cd D:\hmm\verimedia_platform\backend

# 2. Launch FastAPI ASGI Server
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Once running:
* Open your browser to: **`http://localhost:8000`**
* Interactive API Documentation (Swagger): **`http://localhost:8000/docs`**

---

## 4. Running the Forensic Verification Test Suite

```powershell
# Run the automated 6-tier forensic test suite
python D:\hmm\verimedia_platform\backend\tests\test_forensics.py
```
Expected output:
```text
=== ALL FORENSIC ENGINE TESTS PASSED (6/6) ===
```

---

## 5. Troubleshooting & FAQ

* **Port 8000 Already in Use:**
  Run on an alternative port by passing `--port 8080`.
* **Database File:**
  SQLite database is created automatically at `backend/verimedia.db`.
* **Viewing on Mobile (Same Wi-Fi Network):**
  1. Find your laptop's local IPv4 address using `ipconfig` (e.g., `192.168.1.15`).
  2. Launch server with `--host 0.0.0.0`.
  3. Open `http://192.168.1.15:8000` on your mobile phone browser.
