#!/usr/bin/env python3
"""
Prepare portrait photo (assets/avatar.png) for crisp, faithful true-color ASCII art:
  1. Detect slate-blue studio backdrop using calibrated HSV + (B - R) separation.
  2. Flood-fill ONLY border-connected background components so dark blazer shadows
     are NEVER misclassified as background.
  3. Trim 1px inward + feather + color-decontaminate blue rim spill.
  4. Apply gentle LAB luminance CLAHE + unsharp mask (preserving natural skin & cloth tones).
  5. Frame balanced portrait crop (head, hair, neck, white collar, charcoal blazer shoulders).

Outputs:
  - source-color.png   (RGBA cutout used by true-color ASCII generators)
  - source-prepped.png (grayscale white-backed cutout for compatibility)
"""
import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
INP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "assets", "avatar.png")
OUT_COLOR = os.path.join(HERE, "..", "source-color.png")
OUT_GRAY = os.path.join(HERE, "..", "source-prepped.png")


def prep():
    img_bgr = cv2.imread(INP)
    if img_bgr is None:
        print(f"Error: Could not read image at {INP}", file=sys.stderr)
        sys.exit(1)

    h, w = img_bgr.shape[:2]
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    b, g, r = cv2.split(img_bgr.astype(np.float32))
    hue, sat = hsv[:, :, 0], hsv[:, :, 1]
    b_minus_r = b - r

    # Measured separation:
    #   Studio backdrop: hue ~106-107, sat ~93-104, b-r ~+26..+29
    #   Dark blazer:     hue ~113-120, sat ~25-50,  b-r ~+6..+12
    cand_bg = (hue >= 96) & (hue <= 116) & (sat >= 62) & (b_minus_r >= 18)
    is_skin = (r > g) & (g > b) & ((r - b) > 12)
    cand_bg = (cand_bg & (~is_skin)).astype(np.uint8)

    # Keep ONLY background components connected to top, left, or right image borders
    _, labels_cc = cv2.connectedComponents(cand_bg)
    border_labels = (
        set(np.unique(labels_cc[0, :]))
        | set(np.unique(labels_cc[:, 0]))
        | set(np.unique(labels_cc[:, w - 1]))
    )
    border_labels.discard(0)
    is_bg = np.isin(labels_cc, list(border_labels))

    fg = (~is_bg).astype(np.uint8) * 255
    k_close = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, k_close)

    # Keep main connected subject contour filled solidly
    contours, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    main_c = max(contours, key=cv2.contourArea)
    filled = np.zeros_like(fg)
    cv2.drawContours(filled, [main_c], -1, 255, thickness=cv2.FILLED)

    # Erode 1px + gentle feather to remove blue studio edge halo while keeping bottom flush
    k_er = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    inner = cv2.erode(filled, k_er, iterations=1)
    inner[h - 3 :, :] = filled[h - 3 :, :]
    inner[:, :2] = filled[:, :2]
    inner[:, w - 2 :] = filled[:, w - 2 :]
    alpha = cv2.GaussianBlur(inner.astype(np.float32) / 255.0, (0, 0), 0.9)
    alpha[h - 1, :] = filled[h - 1, :] / 255.0

    # Suppress blue spill right at outer silhouette edge
    edge = (alpha > 0.01) & (alpha < 0.97)
    b_clean = np.where(edge, np.minimum(b, (r + g) * 0.50), b)
    bgr_clean = np.clip(np.stack([b_clean, g, r], axis=-1), 0, 255).astype(np.uint8)

    # Gentle LAB luminance enhancement (keeps true natural skin/hair/shirt/blazer colors)
    lab = cv2.cvtColor(bgr_clean, cv2.COLOR_BGR2LAB)
    l_ch, a_ch, b_ch = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=1.45, tileGridSize=(6, 6))
    l_enh = clahe.apply(l_ch)
    l_mix = np.clip(l_ch.astype(np.float32) * 0.50 + l_enh.astype(np.float32) * 0.50, 0, 255).astype(np.uint8)
    l_blur = cv2.GaussianBlur(l_mix, (0, 0), 1.0)
    l_sharp = np.clip(cv2.addWeighted(l_mix, 1.32, l_blur, -0.32, 0), 0, 255).astype(np.uint8)
    enh_bgr = cv2.cvtColor(cv2.merge([l_sharp, a_ch, b_ch]), cv2.COLOR_LAB2BGR)
    enh_rgb = cv2.cvtColor(enh_bgr, cv2.COLOR_BGR2RGB)

    # Balanced portrait crop (headroom + wavy hair + full face + crisp collar + blazer shoulders)
    cy0, cy1 = 18, 460
    cx0, cx1 = 42, 418
    crop_rgb = enh_rgb[cy0:cy1, cx0:cx1]
    crop_alpha = alpha[cy0:cy1, cx0:cx1]

    pil_rgb = Image.fromarray(crop_rgb)
    pil_rgb = ImageEnhance.Color(pil_rgb).enhance(1.10)
    pil_rgb = ImageEnhance.Contrast(pil_rgb).enhance(1.06)
    pil_rgb = ImageEnhance.Brightness(pil_rgb).enhance(1.04)
    crop_rgb = np.array(pil_rgb)

    rgba = np.dstack([crop_rgb, np.clip(crop_alpha * 255.0, 0, 255).astype(np.uint8)])
    Image.fromarray(rgba, mode="RGBA").save(OUT_COLOR)

    # Also write grayscale white-backed copy for backwards compatibility
    gray = cv2.cvtColor(cv2.cvtColor(crop_rgb, cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2GRAY)
    gray_out = np.clip(gray.astype(np.float32) * crop_alpha + 255.0 * (1.0 - crop_alpha), 0, 255).astype(np.uint8)
    cv2.imwrite(OUT_GRAY, gray_out)

    print(f"wrote {OUT_COLOR} ({rgba.shape[1]}x{rgba.shape[0]} RGBA)")
    print(f"wrote {OUT_GRAY} ({gray_out.shape[1]}x{gray_out.shape[0]} L)")


if __name__ == "__main__":
    prep()
