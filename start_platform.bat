@echo off
title VeriMedia Forensics - AI Media Authenticity Platform
echo ======================================================================
echo    VERIMEDIA FORENSICS (TM) - AI MEDIA AUTHENTICITY PLATFORM
echo ======================================================================
echo.
echo Starting FastAPI Multi-Stream Forensic Server...
echo Host URL: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
cd /d "D:\hmm\verimedia_platform\backend"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
pause

