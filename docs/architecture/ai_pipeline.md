# Multi-Stream AI Forensic Pipeline & Mathematical Specifications
**Project:** VeriMedia Forensics  
**Status:** Algorithmic Formulation & Feature Space Synthesis

---

## 1. Multi-Stream Processing Pipeline Architecture

```text
Digital Media Input M
       │
       ├──► [Stream 1: Spatial ELA] ────────► Feature Vector S_ela in [0, 1]
       │
       ├──► [Stream 2: 2D-FFT Frequency] ───► Feature Vector S_fft in [0, 1]
       │
       ├──► [Stream 3: EXIF & Hashes] ──────► Feature Vector S_meta in [0, 1]
       │
       ├──► [Stream 4: Video Temporal] ─────► Feature Vector S_temp in [0, 1]
       │
       └──► [Stream 5: Audio Vocoder] ──────► Feature Vector S_audio in [0, 1]
                                                    │
                                                    ▼
                                   [ Evidence Fusion Matrix ]
                                                    │
                                                    ▼
                                  [ Calibrated Verdict & Risk Tier ]
```

---

## 2. Mathematical Formulations

### 2.1 Frequency Stream (2D-FFT Radial Decomposition)
The 2D Discrete Fourier Transform transforms normalized image $f(x, y)$ of size $M \times N$:
$$F(u, v) = \sum_{x=0}^{M-1} \sum_{y=0}^{N-1} f(x, y) e^{-j 2\pi \left(\frac{ux}{M} + \frac{vy}{N}\right)}$$
The DC-centered log-power spectrum is:
$$S(u, v) = \log(1 + |F_{\text{shifted}}(u, v)|)$$
Radial profile integration over radius $r \in [1, R_{\max}]$:
$$P(r) = \frac{1}{|K_r|} \sum_{(u, v) \in K_r} S(u, v), \quad \text{where } K_r = \{(u,v): \lfloor\sqrt{(u-u_0)^2 + (y-y_0)^2}\rfloor = r\}$$
Periodic upsampling artifact metric:
$$\Omega_{\text{periodic}} = \text{Var}\left( \frac{d^2 P(r)}{dr^2} \right)$$

### 2.2 Error Level Analysis (ELA)
Compression error matrix between original $I_0$ and re-compressed $I_{90}$:
$$\Delta(x, y) = \frac{1}{3} \sum_{c \in \{R,G,B\}} |I_0(x, y, c) - I_{90}(x, y, c)|$$
Local-to-global variance discrepancy ratio:
$$R_{\text{variance}} = \frac{\max(\Delta) - \mu(\Delta)}{\sigma(\Delta) + \epsilon}$$

### 2.3 Evidence Fusion & Uncertainty Calibration
Multi-stream weights:
$$P_{\text{fused}} = \frac{w_1 S_{\text{fft}} + w_2 S_{\text{ela}} + w_3 S_{\text{meta}} + w_4 S_{\text{temp}} + w_5 S_{\text{audio}}}{\sum w_i}$$
Stream discordance penalty:
$$\delta = \max(S) - \min(S)$$
If $\delta > 0.55$, the platform triggers:
$$\text{Class} = \text{"Inconclusive (Evidence Streams In Conflict)"}$$
Ensuring high scientific conservatism and zero false attribution.

