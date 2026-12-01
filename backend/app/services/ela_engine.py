"""
Error Level Analysis (ELA) Forensic Engine
Detects digital manipulation, localized splicing, and face-swapping boundaries
by analyzing JPEG compression error differentials.
Based on Krawetz (2007) and standard forensic steganalysis principles.
"""

import os
from PIL import Image, ImageChops, ImageEnhance
import numpy as np
from typing import Dict, Any


class ELAForensicEngine:
    def __init__(self, resave_quality: int = 90, scale: float = 15.0):
        self.resave_quality = resave_quality
        self.scale = scale

    def analyze_ela(self, image_path: str, output_mask_path: str = None) -> Dict[str, Any]:
        """
        Calculates compression error level difference between original image
        and resaved baseline at 90% JPEG quality.
        """
        temp_resave_path = image_path + ".temp_resave.jpg"
        try:
            with Image.open(image_path) as original_img:
                original_rgb = original_img.convert("RGB")
                
                # Resave at standard known quality
                original_rgb.save(temp_resave_path, "JPEG", quality=self.resave_quality)
                
                with Image.open(temp_resave_path) as resaved_img:
                    # Calculate pixel-wise absolute difference
                    diff_img = ImageChops.difference(original_rgb, resaved_img)

            # Convert to numpy array for quantitative statistical evaluation
            diff_array = np.asarray(diff_img, dtype=np.float32)
            
            # Per-pixel mean across color channels
            channel_mean_diff = np.mean(diff_array, axis=2)
            
            mean_error = float(np.mean(channel_mean_diff))
            max_error = float(np.max(channel_mean_diff))
            std_error = float(np.std(channel_mean_diff))

            # Discrepancy Ratio (Local Peak Variance / Global Baseline)
            # Spliced regions (such as pasted synthetic faces) exhibit sharp localized variance spikes
            local_variance_ratio = (max_error - mean_error) / (std_error + 1e-5)

            # Splicing / Manipulation Probability Calibration
            manipulation_prob = float(1.0 / (1.0 + np.exp(-(local_variance_ratio * 0.45 - 2.8))))
            manipulation_prob = min(max(manipulation_prob, 0.05), 0.95)

            # Save visual ELA mask if requested
            if output_mask_path:
                extrema = diff_img.getextrema()
                max_diff = max([ex[1] for ex in extrema])
                scale_factor = 255.0 / max_diff if max_diff != 0 else 1.0
                enhanced_ela = ImageEnhance.Brightness(diff_img).enhance(scale_factor)
                enhanced_ela.save(output_mask_path, "PNG")

            is_manipulated = bool(manipulation_prob >= 0.65 or local_variance_ratio > 7.5)

            return {
                "status": "success",
                "mean_compression_error": round(mean_error, 2),
                "max_compression_error": round(max_error, 2),
                "error_std_dev": round(std_error, 2),
                "local_variance_ratio": round(local_variance_ratio, 2),
                "manipulation_probability": round(manipulation_prob, 4),
                "is_manipulated": is_manipulated,
                "evidence_summary": (
                    f"ELA indicates {'pronounced localized compression discrepancy typical of image splicing or face insertion' if is_manipulated else 'uniform compression gradient consistent with single-pass capture'}."
                )
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
                "manipulation_probability": 0.50,
                "is_manipulated": False
            }
        finally:
            if os.path.exists(temp_resave_path):
                try:
                    os.remove(temp_resave_path)
                except Exception:
                    pass


ela_engine = ELAForensicEngine()

