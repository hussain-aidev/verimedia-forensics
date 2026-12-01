# Domain Name, Hosting Infrastructure & Production Operating Cost Analysis
**Project:** VeriMedia Forensics  
**Status:** Post-Development Commercial Feasibility & Infrastructure Roadmap

---

## 1. Domain Name Suggestions & Registration Economics

| Candidate Domain Name | Extension | Primary Target Use Case | Initial Registration (Est.) | Annual Renewal (Est.) | Recommended Registrar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`verimedia.ai`** | `.ai` | High-tech AI brand identity | \$65 – \$75 / year (2-yr min) | \$70 – \$80 / year | Namecheap / Porkbun |
| **`verimediaforensics.com`** | `.com` | Formal corporate / enterprise | \$9.98 – \$12.98 / year | \$14.99 / year | Cloudflare Registrar / Porkbun |
| **`deepcheck.app`** | `.app` | Mobile & web consumer tool | \$14.00 – \$18.00 / year | \$16.00 / year | Google Domains / Cloudflare |
| **`authentica.io`** | `.io` | Developer API & SaaS platform | \$35.00 – \$40.00 / year | \$45.00 / year | Porkbun / Namecheap |

> **Recommendation:** For academic presentation and initial launch, a `.com` (e.g., `verimediaforensics.com`) provides maximum brand credibility at the lowest long-term maintenance cost (\$14/year).

---

## 2. Production Hosting & Cloud Infrastructure Comparison

### Solution A: Low-Budget Solution (\$5 – \$12 / month)
* **Target Audience:** University demonstrations, personal portfolio, low-traffic evaluation.
* **Provider:** **Hetzner Cloud (CX22)** or **DigitalOcean Basic Droplet**.
* **Specifications:** 2 vCPU, 4 GB RAM, 40 GB NVMe SSD, 20 TB Bandwidth.
* **Architecture:** Docker Compose running FastAPI, SQLite (or embedded PostgreSQL), and Nginx reverse proxy with automated Let's Encrypt SSL.
* **Monthly Cost:** **~\$5.50 / month**.
* **Pros/Cons:** Extremely economical; handles our optimized CPU multi-stream forensics (2D-FFT, ELA, metadata) easily; not suited for heavy concurrent GPU video decoding.

### Solution B: Balanced Managed Cloud (\$25 – \$45 / month)
* **Target Audience:** Public SaaS beta, multi-user research lab, commercial client demonstrations.
* **Provider:** **Render** or **Railway**.
* **Specifications:**
  - Web Service: 2 GB RAM, 1 vCPU (FastAPI ASGI worker) — \$15/mo.
  - Managed PostgreSQL 16 (1 GB RAM, 10 GB storage) — \$10/mo.
  - Redis cache instance — \$5/mo.
* **Monthly Cost:** **~\$30 / month**.
* **Pros/Cons:** Zero server management; automatic GitHub continuous deployment; automated SSL; zero maintenance overhead.

### Solution C: High-Throughput Scalable Production with GPU (\$110 – \$160 / month)
* **Target Audience:** High-volume video deepfake detection at scale ($>100\text{ videos/hour}$).
* **Provider:** **RunPod Serverless** or **AWS EC2 (g4dn.xlarge)**.
* **Specifications:** 4 vCPU, 16 GB RAM, 1x NVIDIA T4 GPU (16 GB VRAM).
* **Monthly Cost:** **~\$125 / month** (or pay-per-second serverless on RunPod at \$0.20/hour active compute).
* **Pros/Cons:** Lightning-fast deep video frame extraction; higher operating budget.

---

## 3. Production Deployment Step-by-Step Guide

```bash
# 1. Clone repository to production server
git clone https://github.com/your-org/verimedia-forensics.git
cd verimedia-forensics

# 2. Configure environment variables in docker-compose.yml
# Update BACKEND_PUBLIC_URL to https://api.yourdomain.com
# Update FRONTEND_PUBLIC_URL to https://yourdomain.com

# 3. Launch full-stack production platform with Docker Compose
docker compose up -d --build

# 4. Bind DNS Records
# Point A Record '@' and 'api' to your server's Public IPv4 address.
```

