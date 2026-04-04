# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""RGB colour with values clamped to [0, 1]."""


class ColorRGB:
    """RGB colour. All channels are clamped to [0.0, 1.0] on construction."""

    def __init__(self, r: float, g: float, b: float):
        self.r = min(max(r, 0.0), 1.0)
        self.g = min(max(g, 0.0), 1.0)
        self.b = min(max(b, 0.0), 1.0)

    def __repr__(self) -> str:
        # PPM format: three integers in [0, 255]
        return f"{int(self.r * 255)} {int(self.g * 255)} {int(self.b * 255)}"

    def __add__(self, other: "ColorRGB") -> "ColorRGB":
        return ColorRGB(self.r + other.r, self.g + other.g, self.b + other.b)

    def __mul__(self, value) -> "ColorRGB":
        if isinstance(value, float):
            return ColorRGB(self.r * value, self.g * value, self.b * value)
        # ColorRGB * ColorRGB — component-wise product
        return ColorRGB(self.r * value.r, self.g * value.g, self.b * value.b)