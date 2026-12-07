"""
apply watermark in the lower right corner of images
"""

from PIL import Image, ImageDraw, ImageFont
import tyro
from pathlib import Path


def apply_watermark(image, watermark_text):
    """
    Apply a watermark to the bottom-right corner of an image.
    Args:
        image (PIL.Image): The image to watermark.
        watermark_text (str): The text to use as the watermark.
    Returns:
        PIL.Image: The watermarked image.
    """
    drawable = ImageDraw.Draw(image)
    font_size = max(30, image.width // 20)
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except IOError:
        font = ImageFont.load_default()
    text_width, text_height = drawable.textsize(watermark_text, font=font)
    x = image.width - text_width - 10
    y = image.height - text_height - 10
    drawable.text(
        (x, y), watermark_text, font=font, fill=(255, 255, 255, 128), stroke_width=10
    )
    return image


def main(
    directory: Path = Path("."), watermark_text: str = "(C) AS", recursive: bool = True
):
    """
    Apply watermark to all images in a directory.

    Args:
        directory (Path): Directory containing images.
        watermark_text (str): Text to use as watermark.
        recursive (bool): Whether to search directories recursively.
    """
    image_extensions = {".jpg", ".jpeg", ".png"}
    if recursive:
        image_files = [
            p for p in directory.rglob("*") if p.suffix.lower() in image_extensions
        ]
    else:
        image_files = [
            p for p in directory.glob("*") if p.suffix.lower() in image_extensions
        ]

    for image_path in image_files:
        with Image.open(image_path) as img:
            watermarked_img = apply_watermark(img, watermark_text)
            watermarked_img.save(image_path)
            print(f"Applied watermark to {image_path}")


if __name__ == "__main__":
    tyro.cli(main)
