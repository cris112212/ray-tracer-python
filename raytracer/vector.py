# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""3-D vector with standard linear algebra operations."""


class Vector3D:
    """Immutable 3-D vector supporting arithmetic and geometric operations."""

    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self) -> str:
        return f"Vector3D({self.x}, {self.y}, {self.z})"

    # ------------------------------------------------------------------
    # Arithmetic
    # ------------------------------------------------------------------

    def __add__(self, other: "Vector3D") -> "Vector3D":
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __mul__(self, scalar: float) -> "Vector3D":
        """Scalar multiplication: v * k."""
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)

    # ------------------------------------------------------------------
    # Geometry
    # ------------------------------------------------------------------

    def length(self) -> float:
        """Euclidean length (L2 norm)."""
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5

    def normalize(self) -> "Vector3D":
        """Return a unit vector in the same direction."""
        return self * (1.0 / self.length())

    def dot(self, other: "Vector3D") -> float:
        """Dot (inner) product."""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Vector3D") -> "Vector3D":
        """Cross (outer) product."""
        return Vector3D(
            self.y * other.z - self.z * other.y,
            -(self.x * other.z - self.z * other.x),
            self.x * other.y - self.y * other.x,
        )