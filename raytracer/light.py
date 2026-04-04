# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Point light source with ambient, diffuse, and specular intensities."""

from .color import ColorRGB
from .point import Point3D


class PointLight:
    """
    A point light source positioned in 3-D space.

    Parameters
    ----------
    position            : light source position
    ambient_intensity   : background illumination (ColorRGB)
    diffuse_intensity   : Lambertian component (ColorRGB)
    specular_intensity  : Phong specular component (ColorRGB)
    """

    def __init__(
        self,
        position: Point3D,
        ambient_intensity: ColorRGB,
        diffuse_intensity: ColorRGB,
        specular_intensity: ColorRGB,
    ):
        self.position = position
        self.ambient_intensity = ambient_intensity
        self.diffuse_intensity = diffuse_intensity
        self.specular_intensity = specular_intensity

    def __repr__(self) -> str:
        return (
            f"PointLight({self.position}, "
            f"ambient={self.ambient_intensity}, "
            f"diffuse={self.diffuse_intensity}, "
            f"specular={self.specular_intensity})"
        )