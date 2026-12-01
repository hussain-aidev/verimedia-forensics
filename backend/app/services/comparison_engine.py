"""
Authorized Original vs Suspected Media Side-by-Side Forensic Comparison Engine
Compares a verified reference image/video frame with a suspected manipulated file.
Calculates localized pixel differential, Structural Similarity (SSIM), and generates
a comparative forensic heatmap without fabricating synthetic identities.
Based on Wang et al. (IEEE TIP 2004) and forensic difference mapping.
"""

import os
from typing import Dict, Any, Tuple
from PIL import Image, ImageChops, ImageFilter, ImageOps
import numpy as np


class MediaComparisonEngine:
    def __init__(self, target_size: Tuple[int, int] = (512, 512)):
        self.target_size = target_size

    def compare_media(
        self,
        reference_path: str,
        suspected_path: str,
        output_heatmap_path: str = None,
        anonymize_faces: bool = False
    ) -> Dict[str, Any]:
        """
        Performs comparative side-by-side analysis between verified reference
        and suspected manipulated media.
        """
        try:
            # Load and normalize both images to identical dimensions
            with Image.open(reference_path) as ref_img, Image.open(suspected_path) as susp_img:
                ref_rgb = ref_img.convert("RGB").resize(self.target_size, Image.Resampling.LANCZOS)
                susp_rgb = susp_img.convert("RGB").resize(self.target_size, Image.Resampling.LANCZOS)

            ref_arr = np.asarray(ref_rgb, dtype=np.float32)
            susp_arr = np.asarray(susp_rgb, dtype=np.float32)

            # 1. Absolute Difference Matrix
            diff_arr = np.abs(susp_arr - ref_arr)
            channel_mean_diff = np.mean(diff_arr, axis=2) # Grayscale difference

            # 2. Structural Similarity Metric (SSIM approximation)
            mu_ref = np.mean(ref_arr)
            mu_susp = np.mean(susp_arr)
            sigma_ref = np.var(ref_arr)
            sigma_susp = np.var(susp_arr)
            covariance = np.mean((ref_arr - mu_ref) * (susp_arr - mu_susp))

            c1 = (0.01 * 255) ** 2
            c2 = (0.03 * 255) ** 2

            ssim = float(
                ((2 * mu_ref * mu_susp + c1) * (2 * covariance + c2)) /
                ((mu_ref**2 + mu_susp**2 + c1) * (sigma_ref + sigma_susp + c2) + 1e-6)
            )
            ssim = min(max(ssim, 0.0), 1.0)

            # 3. Localized Alteration Mask (Thresholded difference)
            altered_pixels_pct = float(np.count_nonzero(channel_mean_diff > 35.0) / (self.target_size[0] * self.target_size[1])) * 100

            # 4. Detect Concentrated Face / Regional Swapping
            # If differences are clustered heavily in the central facial zone
            h, w = self.target_size
            center_crop_diff = channel_mean_diff[h//4:3*h//4, w//4:3*w//4]
            boundary_diff = channel_mean_diff.copy()
            boundary_diff[h//4:3*h//4, w//4:3*w//4] = 0

            center_mean = float(np.mean(center_crop_diff))
            boundary_mean = float(np.mean(boundary_diff))
            center_concentration_ratio = center_mean / (boundary_mean + 1e-4)

            is_face_swapped = bool(center_concentration_ratio > 2.8 and altered_pixels_pct > 3.0)

            # 5. Generate Visual Heatmap if output path specified
            if output_heatmap_path:
                norm_diff = (channel_mean_diff / (np.max(channel_mean_diff) + 1e-5) * 255).astype(np.uint8)
                diff_img = Image.fromarray(norm_diff)
                # Apply high-contrast forensic color palette (Cyan-to-Red)
                heatmap = ImageOps.colorize(diff_img, black="#090d16", white="#ef4444", mid="#3b82f6")

                if anonymize_faces:
                    # Optional facial privacy blurring
                    heatmap = heatmap.filter(ImageFilter.GaussianBlur(radius=8))

                heatmap.save(output_heatmap_path, "PNG")

            # Final verdict determination
            if is_face_swapped:
                verdict = "Face-Swap or Regional Replacement Detected"
                confidence = round(min(0.70 + (center_concentration_ratio * 0.05), 0.95), 3)
            elif altered_pixels_pct > 15.0:
                verdict = "Substantial Structural Modification Detected"
                confidence = round(min(0.65 + (altered_pixels_pct * 0.01), 0.94), 3)
            elif ssim > 0.92:
                verdict = "Media Streams Highly Consistent (No Structural Swap)"
                confidence = round(ssim, 3)
            else:
                verdict = "Minor Compression or Color Variations"
                confidence = round(1.0 - ssim, 3)

            return {
                "status": "success",
                "structural_similarity_ssim": round(ssim, 4),
                "altered_pixels_percentage": round(altered_pixels_pct, 2),
                "facial_concentration_ratio": round(center_concentration_ratio, 2),
                "is_face_swapped": is_face_swapped,
                "comparison_verdict": verdict,
                "confidence_score": confidence,
                "evidence_summary": (
                    f"Side-by-side comparison against verified original reveals {'sharp localized discrepancy concentrated in the central facial geometry (center-to-boundary variance ratio ' + str(round(center_concentration_ratio, 1)) + ')' if is_face_swapped else 'overall structural alignment with SSIM of ' + str(round(ssim, 3))}."
                )
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
                "comparison_verdict": "Inconclusive Comparison",
                "confidence_score": 0.50
            }


comparison_engine = MediaComparisonEngine()

