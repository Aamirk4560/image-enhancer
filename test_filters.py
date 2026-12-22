import io

import pytest
from PIL import Image

from filters import FILTERS, apply_filter, draw_text, to_bytes


@pytest.mark.parametrize("name", FILTERS)
@pytest.mark.parametrize("mode", ["RGB", "RGBA"])
def test_filters_keep_size_and_mode(name, mode):
    image = Image.new(mode, (20, 10), "orange")
    result = apply_filter(image, name)
    assert (result.size, result.mode) == (image.size, mode)


def test_sepia_does_not_overflow_on_white():
    # White used to wrap around to dark values because 255 * 1.351 > 255.
    result = apply_filter(Image.new("RGB", (1, 1), "white"), "Sepia")
    assert result.getpixel((0, 0)) == (255, 255, 238)


def test_text_leaves_original_unchanged():
    image = Image.new("RGB", (100, 50), "black")
    result = draw_text(image, "Hi", (5, 5), 30, "#FFFFFF")
    assert image.getextrema() == ((0, 0),) * 3
    assert result.getextrema()[0][1] == 255


def test_transparent_image_can_be_saved_as_jpeg():
    data = to_bytes(Image.new("RGBA", (5, 5), (0, 0, 0, 0)), "JPEG")
    assert min(Image.open(io.BytesIO(data)).getpixel((0, 0))) > 250
