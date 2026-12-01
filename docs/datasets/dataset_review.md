# Benchmark Datasets Review, Licensing Compliance & Data Preparation Specifications
**Project:** VeriMedia Forensics  
**Status:** Empirical Dataset Analysis & Ethical Compliance Protocol

---

## 1. Candidate Benchmark Datasets Evaluation

| Dataset Name | Authors & Venue | Modality & Scale | Manipulation Methods Covered | Academic License & Terms | Verification & Platform Suitability |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FaceForensics++ (FF++)** | Rossler et al., ICCV 2019 | 1.8M video frames (1,000 original videos) | Deepfakes, Face2Face, FaceSwap, NeuralTextures | Academic Research Only (Request to TUM/FAU) | Gold standard for baseline evaluation; high utility for spatial and frequency benchmarks. |
| **Celeb-DF (v2)** | Li et al., CVPR 2020 | 5,639 high-quality videos (590 original YouTube clips) | Deepfakes with reduced warping and color boundaries | Non-Commercial Research License | Critical for cross-dataset generalization testing. |
| **Deepfake Detection Challenge (DFDC)** | Dolhansky et al., 2020 | 124,000+ video clips (3,426 paid actors) | Multiple face-swap engines, varied lighting, distractors | DFDC Agreement (Research evaluation) | Large-scale diversity benchmark for real-world validation. |
| **WildDeepfake** | Zi et al., ACM MM 2020 | 7,314 video clips harvested from the Internet | Diverse in-the-wild manipulations, multiple compressions | Non-Commercial Research Use | Real-world compression evaluation without laboratory bias. |
| **CIFAKE** | Bird & Lotfi, Data in Brief 2023 | 120,000 images (60k Real CIFAR-10 vs 60k Stable Diffusion v1.4) | Latent Diffusion Model generation vs genuine photographs | Open Access (CC BY 4.0) | **Ideal for fast local CPU validation** due to standardized $32\times 32$ tensor format. |
| **GenImage** | Zhu et al., NeurIPS 2023 | 1.3M images across 8 generators | Midjourney, Stable Diffusion, Wukong, ADM, Glide, VQ-DM | Open Research License | Cross-generator diffusion benchmark. |
| **ASVspoof 2021** | Wang et al., 2021 | 200+ hours synthetic and genuine speech | Neural TTS (Tacotron, VITS), Voice Conversion (VC) | Open Academic Evaluation Plan | Audio spoofing and voice cloning baseline. |

---

## 2. Ethical Licensing, Privacy & Anti-Leakage Protocol

1. **Non-Commercial Academic Use:**
   All evaluated datasets are restricted to research and validation purposes. No raw biometric dataset images will be packaged into commercial redistributable binaries.

2. **Data Leakage Mitigation:**
   To guarantee empirical validity:
   - **Identity-Disjoint Splits:** Frames from the same human actor or original video must never appear across both training and testing sets.
   - **Temporal Independence:** Frame sequences from a continuous temporal window are grouped as atomic units during dataset partitioning.
   - **Unseen Generator Holdout:** At least two generative architectures (e.g., Latent Diffusion and StyleGAN3) are reserved exclusively as unseen zero-shot evaluation targets.

