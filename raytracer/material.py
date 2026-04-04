# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Phong reflection model material."""

from .color import ColorRGB
from .vector import Vector3D
from .light import PointLight


class PhongMaterial:
    """
    Phong shading material.

    The reflected colour at a surface point is the sum of three components:

    - **Ambient** — constant background illumination, independent of light direction.
    - **Diffuse** — Lambertian reflection, proportional to cos(θ) where θ is the
      angle between the surface normal and the light direction.
    - **Specular** — mirror-like highlight, proportional to cos(α)^shininess where
      α is the angle between the view direction and the ideal reflection direction.

    Parameters
    ----------
    k_ambient   : ambient colour (ColorRGB)
    k_diffuse   : diffuse colour (ColorRGB)
    k_specular  : specular colour (ColorRGB)
    shininess   : specular exponent (higher → sharper highlight)
    """

    def __init__(
        self,
        k_ambient: ColorRGB,
        k_diffuse: ColorRGB,
        k_specular: ColorRGB,
        shininess: float,
    ):
        self.k_ambient = k_ambient
        self.k_diffuse = k_diffuse
        self.k_specular = k_specular
        self.shininess = shininess

    def __repr__(self) -> str:
        return (
            f"PhongMaterial(ambient={self.k_ambient}, diffuse={self.k_diffuse}, "
            f"specular={self.k_specular}, shininess={self.shininess})"
        )

    def shade(
        self,
        light: PointLight,
        light_direction: Vector3D,
        normal: Vector3D,
        view_direction: Vector3D,
        in_shadow: bool,
    ) -> ColorRGB:
        """
        Compute the Phong colour for a surface point.

        Parameters
        ----------
        light           : the light source
        light_direction : unit vector from surface point toward the light
        normal          : unit outward surface normal at the point
        view_direction  : unit vector from surface point toward the eye
        in_shadow       : if True, only the ambient term is returned

        Returns
        -------
        ColorRGB — the shaded colour at this point
        """
        ambient = self.k_ambient * light.ambient_intensity

        if in_shadow:
            return ambient

        n_dot_l = normal.dot(light_direction)
        if n_dot_l < 0.0:
            return ambient

        diffuse = (self.k_diffuse * light.diffuse_intensity) * n_dot_l

        # Ideal reflection direction: r = -l + 2(n·l)n
        reflection = light_direction * (-1.0) + normal * (2.0 * n_dot_l)
        specular_term = abs(view_direction.dot(reflection) ** self.shininess)
        specular = (self.k_specular * light.specular_intensity) * specular_term

        return ambient + diffuse + specular