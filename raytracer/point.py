# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""3-D point in homogeneous space."""

from .vector import Vector3D


class Point3D:
    """A point in 3-D space. Point - Point = Vector; Point + Vector = Point."""

    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self) -> str:
        return f"Point3D({self.x}, {self.y}, {self.z})"

    def __add__(self, v: Vector3D) -> "Point3D":
        """Translate this point by vector *v*."""
        return Point3D(self.x + v.x, self.y + v.y, self.z + v.z)

    def __sub__(self, other: "Point3D") -> Vector3D:
        """Return the vector from *other* to *self* (self − other)."""
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)