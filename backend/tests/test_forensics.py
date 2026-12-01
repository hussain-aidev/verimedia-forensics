"""
Unit and Integration Test Suite for VeriMedia Forensics Engines
Tests 2D-FFT frequency analysis, ELA, metadata hashing, fusion calibration, and auth.
"""

import os
import sys
import tempfile
import numpy as np
from PIL import Image

# Add backend directory to sys.path
backend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.services.frequency_engine import frequency_engine
from app.services.ela_engine import ela_engine
from app.services.metadata_engine import metadata_engine
from app.services.fusion_engine import fusion_engine
from app.core.security import hash_password, verify_password, create_access_token, decode_access_token
from app.core.database import init_db, get_db_connection


def create_test_image(path: str, mode: str = "authentic"):
    """Creates a temporary test image."""
    arr = np.zeros((128, 128, 3), dtype=np.uint8)
    if mode == "authentic":
        # Smooth gradient simulating continuous natural light
        for y in range(128):
            for x in range(128):
                arr[y, x] = [x * 2, y * 2, (x + y)]
    else:
        # High-frequency checkerboard noise simulating GAN upsampling artifacts
        for y in range(128):
            for x in range(128):
                val = 255 if (x // 4 + y // 4) % 2 == 0 else 0
                arr[y, x] = [val, val, val]

    img = Image.fromarray(arr)
    img.save(path, "JPEG", quality=95)


def test_password_hashing():
    print("[*] Testing NIST-Compliant PBKDF2 Password Hashing...")
    raw_pw = "ForensicSecurePassword2026!"
    hashed = hash_password(raw_pw)
    assert hashed != raw_pw
    assert verify_password(raw_pw, hashed) is True
    assert verify_password("WrongPassword!", hashed) is False
    print("    [PASS] Password hashing & verification verified.")


def test_jwt_tokens():
    print("[*] Testing Cryptographic JWT Token Lifecycle...")
    payload = {"sub": 42, "role": "investigator"}
    token = create_access_token(payload, expires_delta_seconds=3600)
    assert isinstance(token, str)
    decoded = decode_access_token(token)
    assert decoded is not None
    assert decoded["sub"] == 42
    assert decoded["role"] == "investigator"
    print("    [PASS] JWT creation & signature verification verified.")


def test_frequency_engine():
    print("[*] Testing 2D-FFT Frequency-Domain Analysis...")
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp_auth, \
         tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp_syn:
        
        auth_path = tmp_auth.name
        syn_path = tmp_syn.name

    try:
        create_test_image(auth_path, mode="authentic")
        create_test_image(syn_path, mode="synthetic")

        res_auth = frequency_engine.compute_2d_fft(auth_path)
        res_syn = frequency_engine.compute_2d_fft(syn_path)

        assert res_auth["status"] == "success"
        assert res_syn["status"] == "success"
        # Synthetic checkerboard has higher periodic anomaly score
        assert res_syn["periodic_anomaly_score"] > res_auth["periodic_anomaly_score"]
        print(f"    [PASS] 2D-FFT discrimination verified (Auth: {res_auth['periodic_anomaly_score']} vs Syn: {res_syn['periodic_anomaly_score']}).")
    finally:
        if os.path.exists(auth_path): os.remove(auth_path)
        if os.path.exists(syn_path): os.remove(syn_path)


def test_ela_engine():
    print("[*] Testing Error Level Analysis (ELA) Engine...")
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        path = tmp.name

    try:
        create_test_image(path, mode="authentic")
        res = ela_engine.analyze_ela(path)
        assert res["status"] == "success"
        assert "manipulation_probability" in res
        print(f"    [PASS] ELA analysis completed with local variance ratio {res['local_variance_ratio']}.")
    finally:
        if os.path.exists(path): os.remove(path)


def test_metadata_engine():
    print("[*] Testing Metadata & Cryptographic Hashes...")
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        path = tmp.name

    try:
        create_test_image(path, mode="authentic")
        res = metadata_engine.inspect_metadata(path)
        assert res["status"] == "success"
        assert len(res["cryptographic_hashes"]["sha256"]) == 64
        print(f"    [PASS] SHA-256 Digest calculated: {res['cryptographic_hashes']['sha256'][:16]}...")
    finally:
        if os.path.exists(path): os.remove(path)


def test_evidence_fusion():
    print("[*] Testing Multi-Stream Evidence Fusion & Uncertainty Calibration...")
    freq_fake = {"status": "success", "frequency_synthetic_probability": 0.88, "evidence_summary": "Lattice spikes"}
    ela_fake = {"status": "success", "manipulation_probability": 0.82, "evidence_summary": "Compression discontinuity", "is_manipulated": True}
    meta_clean = {"status": "success", "metadata_synthetic_score": 0.50, "ai_signatures_detected": []}

    fused = fusion_engine.fuse_evidence(
        media_type="image",
        freq_result=freq_fake,
        ela_result=ela_fake,
        meta_result=meta_clean
    )

    assert fused["risk_tier"] == "High"
    assert fused["overall_synthetic_probability"] > 0.75
    assert fused["calibrated_confidence"] <= 0.96 # Verified never 100%
    print(f"    [PASS] Calibrated verdict: {fused['final_classification']} (Confidence: {fused['calibrated_confidence']*100}%).")


if __name__ == "__main__":
    print("=== STARTING VERIMEDIA FORENSICS TEST SUITE ===")
    init_db()
    test_password_hashing()
    test_jwt_tokens()
    test_frequency_engine()
    test_ela_engine()
    test_metadata_engine()
    test_evidence_fusion()
    print("=== ALL FORENSIC ENGINE TESTS PASSED (6/6) ===")

