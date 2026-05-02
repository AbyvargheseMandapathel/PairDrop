import sys
import os
from PIL import Image

src_image_path = r"C:\Users\ABY\.gemini\antigravity\brain\c9c0bc85-212e-4539-a5be-4edd40928661\fastdrop_logo_1777707991620.png"
dst_folder = r"c:\Users\ABY\Desktop\project\PairDrop\public\images"

targets = [
    ("android-chrome-192x192.png", 192),
    ("android-chrome-512x512.png", 512),
    ("apple-touch-icon.png", 180), # usually 180x180
    ("favicon-96x96.png", 96),
    ("logo_blue_512x512.png", 512),
    ("logo_transparent_white_512x512.png", 512),
    ("mstile-150x150.png", 150)
]

try:
    img = Image.open(src_image_path).convert("RGBA")
    for filename, size in targets:
        resized_img = img.resize((size, size), Image.Resampling.LANCZOS)
        out_path = os.path.join(dst_folder, filename)
        resized_img.save(out_path)
        print(f"Saved {out_path}")
except Exception as e:
    print("Error:", e)
    sys.exit(1)
