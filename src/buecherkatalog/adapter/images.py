"""Photo files: scaled copies without metadata (NFR-06, threat model no. 12 and 14)."""

import io
from collections.abc import Mapping
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

from buecherkatalog.adapter.photo_files import PhotoDirectory
from buecherkatalog.kern.recognition import Box, UnusablePhotoError

MAX_SIDE = 2048
_MARK = "#C62828"
# MPO is how several phones store a JPEG with additional image data.
_FORMATS = {"JPEG", "MPO", "PNG"}
_SUFFIXES = {".jpg", ".jpeg", ".png"}


def upright_image(photos: PhotoDirectory, file: str, max_bytes: int) -> Image.Image:
    """The photo, turned upright; raises UnusablePhotoError with the reason, or PhotoAccessError."""
    # Read as a whole first: a file that is locked for a moment is not a damaged one.
    data = photos.read(file)
    if len(data) > max_bytes:
        raise UnusablePhotoError("Datei zu groß")
    path = Path(file)
    try:
        with Image.open(io.BytesIO(data)) as image:
            if image.format not in _FORMATS:
                raise UnusablePhotoError(f"Bildformat {image.format} wird nicht unterstützt")
            return ImageOps.exif_transpose(image).convert("RGB")
    except Image.DecompressionBombError:
        raise UnusablePhotoError("Datei zu groß") from None
    except UnidentifiedImageError:
        if path.suffix.lower() not in _SUFFIXES:
            name = path.suffix.lstrip(".").upper() or "unbekannt"
            raise UnusablePhotoError(f"Bildformat {name} wird nicht unterstützt") from None
        raise UnusablePhotoError("Datei beschädigt") from None
    except (OSError, SyntaxError, ValueError):
        raise UnusablePhotoError("Datei beschädigt") from None


def spine_image(photos: PhotoDirectory, file: str, box: Box, max_bytes: int) -> Image.Image:
    """The part of the photo that shows one spine, with a little of its surroundings."""
    image = upright_image(photos, file, max_bytes)
    margin_x, margin_y = (0.15 * (box.right - box.left), 0.03 * (box.bottom - box.top))
    left, right = (box.left - margin_x) * image.width, (box.right + margin_x) * image.width
    top, bottom = (box.top - margin_y) * image.height, (box.bottom + margin_y) * image.height
    x, y = max(0, int(left)), max(0, int(top))
    return image.crop(
        (x, y, max(x + 1, min(int(right), image.width)), max(y + 1, min(int(bottom), image.height)))
    )


def numbered_image(
    photos: PhotoDirectory, file: str, boxes: Mapping[int, Box], max_bytes: int
) -> Image.Image:
    """A scaled copy of the photo with a frame and a number for each spine."""
    image = upright_image(photos, file, max_bytes)
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(max(12, image.width // 60))
    for number, box in boxes.items():
        left, top = box.left * image.width, box.top * image.height
        right, bottom = max(left, box.right * image.width), max(top, box.bottom * image.height)
        draw.rectangle((left, top, right, bottom), outline=_MARK, width=2)
        draw.rectangle(draw.textbbox((left, top), str(number), font=font), fill=_MARK)
        draw.text((left, top), str(number), fill="white", font=font)
    return image


def jpeg(image: Image.Image) -> bytes:
    """Newly encoded; carries nothing but pixels."""
    image.info.clear()
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=88)
    return buffer.getvalue()


def scaled_jpeg(photos: PhotoDirectory, file: str, max_bytes: int) -> bytes:
    """Newly encoded copy for the recognition service."""
    image = upright_image(photos, file, max_bytes)
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return jpeg(image)
