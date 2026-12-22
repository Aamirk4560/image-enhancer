"""Image filters used by the app. None of them modify the image passed in."""

import io

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

SEPIA = np.array([[0.393, 0.769, 0.189], [0.349, 0.686, 0.168], [0.272, 0.534, 0.131]])

# Filters with a strength slider: (minimum, maximum, default).
ADJUSTABLE = {
    "Brightness": (0.1, 2.0, 1.0),
    "Contrast": (0.1, 2.0, 1.0),
    "Sharpness": (0.0, 2.0, 1.0),
    "Blur": (0.0, 10.0, 2.0),
}
FILTERS = ["Original", "Grayscale", "Sepia", "Invert", *ADJUSTABLE]


def load_image(file) -> Image.Image:
    """Open an image upright, keeping transparency when it has any."""
    image = ImageOps.exif_transpose(Image.open(file))
    return image.convert("RGBA" if image.has_transparency_data else "RGB")


def apply_filter(image: Image.Image, name: str, strength: float = 1.0) -> Image.Image:
    alpha = image.getchannel("A") if image.mode == "RGBA" else None
    rgb = image.convert("RGB")

    if name == "Original":
        result = rgb
    elif name == "Grayscale":
        result = ImageOps.grayscale(rgb).convert("RGB")
    elif name == "Sepia":
        pixels = np.asarray(rgb) @ SEPIA.T
        result = Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))
    elif name == "Invert":
        result = ImageOps.invert(rgb)
    elif name == "Blur":
        result = rgb.filter(ImageFilter.GaussianBlur(strength))
    elif name in ADJUSTABLE:
        result = getattr(ImageEnhance, name)(rgb).enhance(strength)
    else:
        raise ValueError(f"Unknown filter: {name}")

    if alpha is not None:
        result.putalpha(alpha)
    return result


def draw_text(image: Image.Image, text: str, position: tuple[int, int], size: int, color: str) -> Image.Image:
    result = image.copy()
    font = ImageFont.load_default(size)
    ImageDraw.Draw(result).text(position, text, font=font, fill=color)
    return result


def to_bytes(image: Image.Image, image_format: str) -> bytes:
    """Encode an image. JPEG has no transparency, so it gets a white background."""
    if image_format == "JPEG" and image.mode == "RGBA":
        background = Image.new("RGB", image.size, "white")
        background.paste(image, mask=image.getchannel("A"))
        image = background
    buffer = io.BytesIO()
    image.save(buffer, format=image_format)
    return buffer.getvalue()
