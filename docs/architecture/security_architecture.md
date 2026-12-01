# Cybersecurity Architecture & Privacy Defense Protocol
**Project:** VeriMedia Forensics  
**Compliance Standard:** NIST SP 800-63B / GDPR Article 17 (Right to Erasure)

---

## 1. Authentication & Cryptographic Standards

* **Password Hashing:** PBKDF2-HMAC-SHA256 with 600,000 iterations and unique 16-byte cryptographically secure salts.
* **Session Management:** Stateless HS256 JWT tokens with configurable expiration (24 hours).
* **Integrity Hashing:** Every uploaded media file is cryptographically hashed with SHA-256 upon arrival to guarantee chain-of-custody.

---

## 2. Media Privacy & Zero-Retention Policy

1. **Private by Default:** User uploads are stored in an isolated, unindexed vault (`backend/uploads/`) and are never publicly indexed or accessible without authentication.
2. **Permanent Data Erasure:** 
   The platform provides a one-click permanent erasure endpoint:
   ```http
   DELETE /api/v1/media/{job_uuid}
   ```
   This immediately deletes the physical media file, generated ELA masks, PDF reports, and associated relational database rows.
3. **No Model Training on Private Data:**
   User-uploaded files are strictly used for inference and are never used for continuous model re-training without explicit, informed consent.

