"""
Metadata, Cryptographic Provenance & EXIF Forensic Engine
Calculates SHA-256 cryptographic file digest, extracts EXIF hardware tags,
and scans for AI Generator signature metadata (Stable Diffusion, Midjourney, DALL-E, C2PA).
"""

import hashlib
import os
from typing import Dict, Any, List
from PIL import Image, ExifTags


class MetadataForensicEngine:
    KNOWN_AI_SIGNATURES = [
        "stable diffusion", "midjourney", "dall-e", "novelai", "comfyui",
        "automatic1111", "adobe firefly", "generative ai", "c2pa",
        "civitai", "photoshop generative", "diffusers", "invokeai"
    ]

    def compute_file_hashes(self, file_path: str) -> Dict[str, str]:
        """
        Computes SHA-256, SHA-1, and MD5 cryptographic digests for chain of custody.
        """
        sha256 = hashlib.sha256()
        md5 = hashlib.md5()
        sha1 = hashlib.sha1()

        with open(file_path, "rb") as f:
            while chunk := f.read(65536):
                sha256.update(chunk)
                md5.update(chunk)
                sha1.update(chunk)

        return {
            "sha256": sha256.hexdigest(),
            "sha1": sha1.hexdigest(),
            "md5": md5.hexdigest()
        }

    def inspect_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Inspects image container chunks, EXIF tags, and scans for synthetic generation cues.
        """
        file_hashes = self.compute_file_hashes(file_path)
        file_size_bytes = os.path.getsize(file_path)
        
        extracted_exif: Dict[str, str] = {}
        ai_signatures_found: List[str] = []
        has_camera_hardware = False
        software_field = ""
        c2pa_detected = False

        # Scan raw binary stream for C2PA JUMBF marker
        try:
            with open(file_path, "rb") as f:
                header_bytes = f.read(131072) # Read first 128KB
                if b"c2pa" in header_bytes.lower() or b"jumb" in header_bytes:
                    c2pa_detected = True
                    ai_signatures_found.append("C2PA Content Credentials Manifest Marker")
        except Exception:
            pass

        # Parse EXIF via Pillow
        try:
            with Image.open(file_path) as img:
                info_dict = img.info or {}
                
                # Check PNG text chunks (Commonly contains Stable Diffusion generation prompt)
                for key, val in info_dict.items():
                    val_str = str(val).lower()
                    for sig in self.KNOWN_AI_SIGNATURES:
                        if sig in val_str and sig not in [s.lower() for s in ai_signatures_found]:
                            ai_signatures_found.append(f"PNG Metadata tag '{key}' references '{sig}'")

                # Parse EXIF
                raw_exif = img.getexif()
                if raw_exif:
                    for tag_id, value in raw_exif.items():
                        tag_name = ExifTags.TAGS.get(tag_id, str(tag_id))
                        val_str = str(value).strip()
                        extracted_exif[tag_name] = val_str[:250] # Truncate long strings

                        # Detect camera hardware authenticity tags
                        if tag_name in ["Make", "Model", "LensModel", "FocalLength", "ISOSpeedRatings"]:
                            has_camera_hardware = True

                        if tag_name == "Software":
                            software_field = val_str
                            for sig in self.KNOWN_AI_SIGNATURES:
                                if sig in val_str.lower():
                                    ai_signatures_found.append(f"EXIF Software tag specifies '{val_str}'")

        except Exception as e:
            extracted_exif["parse_error"] = str(e)

        # Authenticity assessment from metadata
        if ai_signatures_found:
            meta_class = "AI-Generated (Proven by Metadata)"
            synthetic_meta_score = 0.98
        elif has_camera_hardware:
            meta_class = "Optical Camera Sensor Captured"
            synthetic_meta_score = 0.15
        else:
            meta_class = "Stripped / Synthetic Inconclusive"
            synthetic_meta_score = 0.50

        return {
            "status": "success",
            "file_size_kb": round(file_size_bytes / 1024, 2),
            "cryptographic_hashes": file_hashes,
            "has_exif": bool(len(extracted_exif) > 0),
            "has_camera_hardware_tags": has_camera_hardware,
            "c2pa_provenance_marker": c2pa_detected,
            "ai_signatures_detected": ai_signatures_found,
            "metadata_classification": meta_class,
            "metadata_synthetic_score": synthetic_meta_score,
            "software_registered": software_field or "None",
            "extracted_exif": extracted_exif
        }


metadata_engine = MetadataForensicEngine()

