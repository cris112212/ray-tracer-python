# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Triangular face — a Plane with a Phong material attached."""

from .plane import Plane
from .point import Point3D
from .material import PhongMaterial


class TriangularFace(Plane):
    """
    A shaded triangular face: a Plane with an associated PhongMaterial.

    Inherits ray–triangle intersection from Plane and adds shading data.

    Parameters
    ----------
    p1, p2, p3  : the three vertices (Point3D)
    material    : the Phong reflection material for this face
    """

    def __init__(self, p1: Point3D, p2: Point3D, p3: Point3D, material: PhongMaterial):
        super().__init__(p1, p2, p3)
        self.material = material

    def __repr__(self) -> str:
        return f"TriangularFace({super().__repr__()}, material={self.material})"