# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""PPM image: a 2-D grid of RGB pixels with PPM export."""

from io import StringIO
from .color import ColorRGB


class Image:
    """
    A raster image stored as a 2-D grid of ColorRGB pixels.

    Pixels are initialised to black (0, 0, 0). Indices are 1-based.

    Parameters
    ----------
    height : number of pixel rows
    width  : number of pixel columns
    """

    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self._pixels = [
            [ColorRGB(0.0, 0.0, 0.0) for _ in range(width)]
            for _ in range(height)
        ]

    def __repr__(self) -> str:
        """Return the image in PPM P3 format (ASCII)."""
        buf = StringIO()
        buf.write("P3\n")
        buf.write("# Ray-traced image\n")
        buf.write(f"{self.width} {self.height}\n")
        buf.write("255\n")
        for row in self._pixels:
            buf.write(" ".join(str(px) for px in row) + "\n")
        result = buf.getvalue()
        buf.close()
        return result

    def set_pixel(self, row: int, col: int, color: ColorRGB) -> None:
        """Set the pixel at (row, col) — 1-indexed."""
        self._pixels[row - 1][col - 1] = color

    def get_pixel(self, row: int, col: int) -> ColorRGB:
        """Return the pixel at (row, col) — 1-indexed."""
        return self._pixels[row - 1][col - 1]

    def save_ppm(self, filename: str) -> None:
        """Write the image to *filename* in PPM P3 format."""
        with open(filename, "w") as f:
            f.write(str(self))
        print(f"Saved: {filename}")