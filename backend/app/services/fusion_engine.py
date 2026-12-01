"""
Multi-Stream Evidence Fusion & Uncertainty Calibration Module
Aggregates forensic evidence across spatial, frequency, temporal, audio,
and metadata streams. Produces calibrated classifications with explicit uncertainty margins.
"""

from typing import Dict, Any, List
import numpy as np


class EvidenceFusionEngine:
    def fuse_evidence(
        self,
        media_type: str,
        freq_result: Dict[str, Any] = None,
        ela_result: Dict[str, Any] = None,
        meta_result: Dict[str, Any] = None,
        video_result: Dict[str, Any] = None,
        audio_result: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Synthesizes multi-stream forensic probabilities into calibrated final assessment.
        """
        evidence_weights = {}
        stream_scores = {}
        technical_findings: List[str] = []

        # 1. Image Evidence Stream
        if media_type in ["image", "photo"]:
            # Metadata stream
            if meta_result and meta_result.get("status") == "success":
                m_score = meta_result.get("metadata_synthetic_score", 0.50)
                if meta_result.get("ai_signatures_detected"):
                    # Proven AI generation via metadata
                    stream_scores["metadata"] = 0.98
                    evidence_weights["metadata"] = 0.40
                    technical_findings.extend(meta_result.get("ai_signatures_detected", []))
                elif meta_result.get("has_camera_hardware_tags"):
                    stream_scores["metadata"] = 0.15
                    evidence_weights["metadata"] = 0.20
                    technical_findings.append(f"Camera Hardware Verified: {meta_result.get('extracted_exif', {}).get('Make', '')} {meta_result.get('extracted_exif', {}).get('Model', '')}")

            # Frequency stream (2D-FFT)
            if freq_result and freq_result.get("status") == "success":
                f_score = freq_result.get("frequency_synthetic_probability", 0.50)
                stream_scores["frequency_fft"] = f_score
                evidence_weights["frequency_fft"] = 0.35
                technical_findings.append(freq_result.get("evidence_summary", ""))

            # Spatial ELA stream
            if ela_result and ela_result.get("status") == "success":
                e_score = ela_result.get("manipulation_probability", 0.50)
                stream_scores["spatial_ela"] = e_score
                evidence_weights["spatial_ela"] = 0.25
                technical_findings.append(ela_result.get("evidence_summary", ""))

        # 2. Video Evidence Stream
        elif media_type in ["video", "clip"]:
            if video_result and video_result.get("status") == "success":
                v_score = video_result.get("video_deepfake_probability", 0.50)
                stream_scores["video_temporal"] = v_score
                evidence_weights["video_temporal"] = 0.55
                technical_findings.append(video_result.get("evidence_summary", ""))

            if freq_result and freq_result.get("status") == "success":
                stream_scores["frame_frequency"] = freq_result.get("frequency_synthetic_probability", 0.50)
                evidence_weights["frame_frequency"] = 0.25

            if meta_result and meta_result.get("status") == "success":
                stream_scores["metadata"] = meta_result.get("metadata_synthetic_score", 0.50)
                evidence_weights["metadata"] = 0.20

        # 3. Audio Evidence Stream
        elif media_type in ["audio", "voice"]:
            if audio_result and audio_result.get("status") == "success":
                a_score = audio_result.get("audio_synthetic_probability", 0.50)
                stream_scores["audio_spectrogram"] = a_score
                evidence_weights["audio_spectrogram"] = 0.70
                technical_findings.append(audio_result.get("evidence_summary", ""))

            if meta_result and meta_result.get("status") == "success":
                stream_scores["metadata"] = meta_result.get("metadata_synthetic_score", 0.50)
                evidence_weights["metadata"] = 0.30

        # Weighted Evidence Aggregation
        if stream_scores and evidence_weights:
            total_weight = sum(evidence_weights.values())
            weighted_prob = sum(stream_scores[k] * evidence_weights[k] for k in stream_scores) / total_weight
            
            # Check Stream Divergence (Discordance between streams)
            scores_list = list(stream_scores.values())
            divergence = float(np.max(scores_list) - np.min(scores_list)) if len(scores_list) > 1 else 0.0
        else:
            weighted_prob = 0.50
            divergence = 0.0

        # Final Classification Logic with Inconclusive Thresholding
        has_ai_meta = bool(meta_result and meta_result.get("ai_signatures_detected"))
        is_ela_manip = bool(ela_result and ela_result.get("is_manipulated"))
        is_freq_anom = bool(freq_result and freq_result.get("is_anomalous"))

        if divergence > 0.55 and not has_ai_meta:
            final_class = "Inconclusive (Evidence Streams In Conflict)"
            confidence = round(0.50 + abs(weighted_prob - 0.50) * 0.4, 3)
            risk_tier = "Medium"
        elif weighted_prob >= 0.75:
            if media_type in ["video", "clip"]:
                final_class = "Deepfake Detected or Suspected"
            elif is_ela_manip and not is_freq_anom:
                final_class = "AI-Manipulated (Localized Splicing / Face-Swap)"
            else:
                final_class = "AI-Generated"
            confidence = round(min(weighted_prob, 0.96), 3) # Never claim 100%
            risk_tier = "High"
        elif weighted_prob <= 0.35:
            final_class = "Apparently Authentic"
            confidence = round(min(1.0 - weighted_prob, 0.94), 3)
            risk_tier = "Low"
        else:
            final_class = "Inconclusive (Weak Forensic Signature)"
            confidence = round(0.52 + abs(weighted_prob - 0.50), 3)
            risk_tier = "Medium"

        return {
            "final_classification": final_class,
            "overall_synthetic_probability": round(weighted_prob, 4),
            "calibrated_confidence": confidence,
            "risk_tier": risk_tier,
            "stream_divergence_delta": round(divergence, 3),
            "individual_stream_scores": stream_scores,
            "evidence_weights": evidence_weights,
            "technical_findings": technical_findings,
            "scientific_disclaimer": (
                "Forensic assessment represents a probabilistic multi-stream evaluation based on current digital forensic models. "
                "Automated detection does not constitute definitive judicial proof."
            )
        }


fusion_engine = EvidenceFusionEngine()

