# 🛡️ VeriMedia Forensics — Multi-Stream AI Media Authenticity & Deepfake Detection Platform

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

An enterprise-grade, scientifically grounded digital forensics platform engineered to detect generative AI imagery, deepfake manipulations, voice synthesis, and facial tampering across images, video, and audio.

---

## ⚡ Core Forensic Engines & Methodology

```
┌────────────────────────────────────────────────────────────────────────┐
│                   MULTI-STREAM FORENSIC PIPELINE                       │
├──────────────────────────────────┬─────────────────────────────────────┤
│ 1. 2D-FFT SPECTRAL FREQUENCY     │ 2. ERROR LEVEL ANALYSIS (ELA)       │
│ Azimuthal integral spots periodic│ Quantization error & compression    │
│ lattice grid artifacts from GANs │ variance for localized splicing     │
├──────────────────────────────────┼─────────────────────────────────────┤
│ 3. CRYPTOGRAPHIC PROVENANCE      │ 4. AUDIO MEL-SPECTORGRAM            │
│ SHA-256 digests, EXIF metadata   │ Vocoder acoustic analysis & high-   │
│ & C2PA Content Credentials scan  │ frequency spectral roll-off check   │
├──────────────────────────────────┼─────────────────────────────────────┤
│ 5. TEMPORAL VIDEO BOUNDARY       │ 6. EVIDENCE CALIBRATION FUSION      │
│ Inter-frame jitter & optical flow│ Multi-stream uncertainty-calibrated │
│ inconsistency across video frames│ probabilistic fusion & PDF reports  │
└──────────────────────────────────┴─────────────────────────────────────┘
```

---

## 🚀 Key Features
- **Multi-Stream Forensic Evidence Fusion:** Synthesizes spatial, frequency, metadata, temporal, and audio signals into calibrated probabilistic classifications (never falsely claiming 100% certainty).
- **Face-Swap & Splicing Heatmap Comparison:** Pixel-level SSIM structural comparison between reference and suspected media with anonymization masks.
- **Automated Forensic PDF Audit Reports:** Instant generation of tamper-evident forensic PDF documents containing technical evidence findings, SHA-256 signatures, and risk tiers.
- **5,000+ Academic Paper Research Database:** Built-in literature discovery and systematic screening database for digital media forensics.
- **Lightweight CPU Optimization:** Quantized signal processing capable of running smoothly on standard commercial hardware without requiring dedicated GPUs.

---

## 🛠️ Architecture & Tech Stack
- **Backend:** FastAPI (Async Python 3.11), Uvicorn, SQLite (WAL Concurrency) / PostgreSQL-ready
- **Signal Processing & ML:** NumPy, SciPy (2D-FFT Azimuthal Integrals), Pillow (ELA Engine), OpenCV
- **Reporting:** ReportLab (Automated PDF evidence generation)
- **Frontend:** Responsive Single-Page Application (HTML5, Tailwind CSS, Chart.js, PWA Manifest)
- **Mobile Architecture:** React Native / Expo compatible shared REST API

---

## ⚡ Quick Start & Local Setup

### Option 1: Native Windows Setup (One-Click)
```cmd
# Double click the launcher script:
start_platform.bat
```

### Option 2: Manual Terminal Execution
```bash
# 1. Clone the repository
git clone https://github.com/hussain-aidev/verimedia-forensics.git
cd verimedia-forensics

# 2. Install dependencies
cd backend
pip install -r requirements.txt

# 3. Start the FastAPI Forensic Gateway
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Interactive Web App: `http://localhost:8000`  
Interactive Swagger API Documentation: `http://localhost:8000/docs`

---

## 📊 Scientific Disclaimers & Ethics
Forensic assessments represent probabilistic evaluations based on digital signal anomalies and generative artifact detection models. Automated detection tools assist forensic analysts and do not constitute absolute judicial proof.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Developed with precision by **[Hussain Shahbaz](https://github.com/hussain-aidev)**.
