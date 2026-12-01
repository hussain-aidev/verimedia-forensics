"""
Frequency-Domain Forensic Engine (2D-FFT & Azimuthal Average Spectral Profiling)
Detects structural periodic artifacts produced by GAN upsampling and diffusion decoders.
Based on Frank et al. (ICML 2020) and F3-Net (Qian et al., ECCV 2020).
"""

import numpy as np
from PIL import Image
import os
from typing import Dict, Any, Tuple


class FrequencyForensicEngine:
    def __init__(self, target_size: Tuple[int, int] = (256, 256)):
        self.target_size = target_size

    def compute_2d_fft(self, image_path: str) -> Dict[str, Any]:
        """
        Executes 2D Fast Fourier Transform on grayscale image representation.
        Calculates azimuthal (radial) average spectral power distribution.
        """
        try:
            with Image.open(image_path) as img:
                img_gray = img.convert("L").resize(self.target_size, Image.Resampling.BILINEAR)
                img_array = np.asarray(img_gray, dtype=np.float32)

            # Center pixel values
            img_array = img_array - np.mean(img_array)

            # Apply 2D-FFT and shift DC frequency component to center
            fft2 = np.fft.fft2(img_array)
            fft_shift = np.fft.fftshift(fft2)
            magnitude_spectrum = np.abs(fft_shift)

            # Logarithmic compression of magnitude for dynamic range
            log_spectrum = np.log1p(magnitude_spectrum)

            # Compute Azimuthal (Radial) Average
            h, w = log_spectrum.shape
            center_y, center_x = h // 2, w // 2
            y, x = np.indices((h, w))
            r = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2).astype(int)

            max_radius = min(center_x, center_y)
            radial_profile = []
            for radius in range(1, max_radius):
                mask = r == radius
                if np.any(mask):
                    radial_profile.append(float(np.mean(log_spectrum[mask])))
                else:
                    radial_profile.append(0.0)

            radial_array = np.array(radial_profile)

            # High-Frequency Energy Ratio (HF / Total Energy)
            halfway = len(radial_array) // 2
            low_freq_energy = float(np.sum(radial_array[:halfway]))
            high_freq_energy = float(np.sum(radial_array[halfway:]))
            total_energy = low_freq_energy + high_freq_energy + 1e-7
            hf_ratio = high_freq_energy / total_energy

            # Peak-to-Valley Periodic Discrepancy metric
            # Natural camera sensors exhibit smooth $1/f^\alpha$ power decay;
            # GAN transposed convolutions introduce artificial periodic resonant spikes
            diff_second_order = np.diff(radial_array, n=2)
            periodic_anomaly_score = float(np.std(diff_second_order))

            # Calibrate synthetic probability from frequency signature
            # Empirical sigmoid mapping
            synthetic_score = float(1.0 / (1.0 + np.exp(-(periodic_anomaly_score * 8.0 - 1.8))))
            synthetic_score = min(max(synthetic_score, 0.02), 0.98)

            return {
                "status": "success",
                "high_frequency_ratio": round(hf_ratio, 4),
                "periodic_anomaly_score": round(periodic_anomaly_score, 4),
                "frequency_synthetic_probability": round(synthetic_score, 4),
                "spectral_decay_smoothness": round(float(np.mean(np.abs(np.diff(radial_array)))), 4),
                "is_anomalous": bool(synthetic_score >= 0.65),
                "evidence_summary": (
                    f"Frequency spectrum shows {'elevated periodic lattice spikes characteristic of synthetic upsampling' if synthetic_score >= 0.65 else 'natural continuous 1/f spectral energy decay typical of optical camera sensors'}."
                )
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
                "frequency_synthetic_probability": 0.50,
                "is_anomalous": False
            }


frequency_engine = FrequencyForensicEngine()

