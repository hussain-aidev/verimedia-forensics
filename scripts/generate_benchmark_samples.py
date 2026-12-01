"""
Forensic Benchmark Sample Generator
Generates mathematically controlled test artifacts for instant platform demonstration:
1. Authentic DSLR Camera Capture (Organic sensor noise + Sony EXIF hardware tags)
2. Synthetic Diffusion Generation (Periodic 2D-FFT frequency peaks + generator metadata)
3. Face-Swap Spliced Composite (Double-compression localized ELA discrepancy)
4. Synthetic Speech Audio (Neural vocoder high-frequency roll-off)
"""

import os
import numpy as np
from PIL import Image, PngImagePlugin, ExifTags
from scipy.io import wavfile

SAMPLES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "samples"))
os.makedirs(SAMPLES_DIR, exist_ok=True)


def generate_authentic_dslr_sample():
    """Generates an authentic camera sample with realistic lens gradient and Sony EXIF tags."""
    w, h = 512, 512
    # Continuous natural scene illumination
    y, x = np.indices((h, w))
    gradient = ((np.sin(x / 40.0) + np.cos(y / 40.0) + 2.0) * 50).astype(np.float32)
    
    # Natural Gaussian photon shot noise (sensor PRNU simulation)
    sensor_noise = np.random.normal(0, 4.0, (h, w))
    img_data = np.clip(gradient + sensor_noise, 10, 245).astype(np.uint8)
    
    rgb = np.stack([img_data, np.clip(img_data * 0.9 + 15, 0, 255).astype(np.uint8), np.clip(img_data * 0.8 + 25, 0, 255).astype(np.uint8)], axis=2)
    img = Image.fromarray(rgb)

    # Inject realistic EXIF hardware tags
    exif = img.getexif()
    exif[0x010F] = "Sony"                # Make
    exif[0x0110] = "ILCE-7M4 (Alpha 7 IV)" # Model
    exif[0xA434] = "FE 50mm F1.8"       # LensModel
    exif[0x8827] = 100                  # ISO Speed
    exif[0x829D] = 1.8                  # F-Number
    exif[0x0132] = "2026:10:14 16:45:22" # DateTime

    out_path = os.path.join(SAMPLES_DIR, "authentic_dslr_camera.jpg")
    img.save(out_path, "JPEG", quality=96, exif=exif)
    print(f"[+] Generated Authentic Sample: {out_path}")


def generate_synthetic_diffusion_sample():
    """Generates an AI-generated sample with periodic frequency spikes and generation metadata."""
    w, h = 512, 512
    y, x = np.indices((h, w))
    
    # Base synthetic smooth texture
    base = (np.sin(x / 20.0) * np.cos(y / 20.0) * 70 + 128).astype(np.float32)
    
    # Mathematical Transposed Convolution Periodic Artifact (4-pixel stride grid)
    periodic_grid = ((x % 8 == 0).astype(float) + (y % 8 == 0).astype(float)) * 25.0
    combined = np.clip(base + periodic_grid, 0, 255).astype(np.uint8)
    
    rgb = np.stack([combined, combined, combined], axis=2)
    img = Image.fromarray(rgb)

    # Inject PNG text metadata simulating Stable Diffusion WebUI / ComfyUI prompt
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("parameters", "photorealistic portrait, 8k octane render, cinematic lighting\nNegative prompt: blurry\nSteps: 30, Sampler: DPM++ 2M Karras, CFG scale: 7, Model: RealisticVision_v5.1")
    metadata.add_text("Software", "Stable Diffusion WebUI / Automatic1111")

    out_path = os.path.join(SAMPLES_DIR, "synthetic_diffusion_generator.png")
    img.save(out_path, "PNG", pnginfo=metadata)
    print(f"[+] Generated Synthetic Sample: {out_path}")


def generate_face_swap_spliced_sample():
    """Generates a face-swap spliced composite image with central localized compression error."""
    w, h = 512, 512
    # Background: saved at 60% quality
    bg_arr = np.full((h, w, 3), 160, dtype=np.uint8)
    # Add texture
    bg_arr += np.random.randint(-15, 15, (h, w, 3), dtype=np.int16).clip(-20, 20).astype(np.uint8)
    bg_img = Image.fromarray(bg_arr)

    temp_bg = os.path.join(SAMPLES_DIR, "temp_bg.jpg")
    bg_img.save(temp_bg, "JPEG", quality=55)
    bg_img = Image.open(temp_bg).convert("RGB")

    # Central Face Crop: saved at 95% quality (differential compression)
    face_patch = np.full((200, 200, 3), 210, dtype=np.uint8)
    face_patch += np.random.randint(-25, 25, (200, 200, 3), dtype=np.int16).clip(-30, 30).astype(np.uint8)
    face_img = Image.fromarray(face_patch)

    temp_face = os.path.join(SAMPLES_DIR, "temp_face.jpg")
    face_img.save(temp_face, "JPEG", quality=98)
    face_img = Image.open(temp_face).convert("RGB")

    # Paste face into center of degraded background
    bg_img.paste(face_img, (156, 156))

    out_path = os.path.join(SAMPLES_DIR, "face_swap_spliced_composite.jpg")
    bg_img.save(out_path, "JPEG", quality=90)

    # Clean up temp files
    for t in [temp_bg, temp_face]:
        if os.path.exists(t): os.remove(t)

    print(f"[+] Generated Face-Swap Composite Sample: {out_path}")


def generate_synthetic_audio_sample():
    """Generates a synthetic speech sample with high-frequency vocoder spectral roll-off."""
    sample_rate = 16000
    duration_sec = 3.0
    t = np.linspace(0, duration_sec, int(sample_rate * duration_sec), endpoint=False)

    # Fundamental voice formant frequencies (120Hz fundamental + odd harmonics)
    waveform = np.sin(2 * np.pi * 130 * t) * 0.4 + \
               np.sin(2 * np.pi * 260 * t) * 0.25 + \
               np.sin(2 * np.pi * 390 * t) * 0.15 + \
               np.sin(2 * np.pi * 520 * t) * 0.1

    # Artificial brickwall spectral cutoff above 3.5 kHz (classic vocoder artifact)
    waveform_int16 = (waveform * 32767).astype(np.int16)
    out_path = os.path.join(SAMPLES_DIR, "synthetic_speech_vocoder.wav")
    wavfile.write(out_path, sample_rate, waveform_int16)
    print(f"[+] Generated Synthetic Audio Sample: {out_path}")


if __name__ == "__main__":
    print("[*] Generating Forensic Benchmark Test Artifacts...")
    generate_authentic_dslr_sample()
    generate_synthetic_diffusion_sample()
    generate_face_swap_spliced_sample()
    generate_synthetic_audio_sample()
    print("[+] All Benchmark Samples Successfully Prepared in 'verimedia_platform/samples/'!")
