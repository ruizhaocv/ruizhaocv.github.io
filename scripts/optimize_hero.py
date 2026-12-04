from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "images" / "image.png"
webp = ROOT / "images" / "hero-desert.webp"
jpeg = ROOT / "images" / "hero-desert.jpg"

with Image.open(source) as image:
    rgb = image.convert("RGB")
    rgb.save(webp, format="WEBP", quality=86, method=6)
    rgb.save(jpeg, format="JPEG", quality=88, optimize=True, progressive=True)
