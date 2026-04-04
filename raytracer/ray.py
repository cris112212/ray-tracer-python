# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Ray: a directed line from an origin point through a destination point."""

from .point import Point3D

_TOLERANCE = 1e-10


class CoincidentPointsError(Exception):
    """Raised when a ray is constructed from two identical points."""


class Ray:
    """
    A ray defined by an origin point and a unit direction vector.

    The direction is computed as (destination − origin).normalize().

    Raises
    ------
    CoincidentPointsError
        If *origin* and *destination* are the same point (within tolerance).
    """

    def __init__(self, origin: Point3D, destination: Point3D):
        self.origin = origin
        self.destination = destination
        direction = destination - origin
        if direction.length() < _TOLERANCE:
            raise CoincidentPointsError(
                f"Origin and destination are too close: {origin}, {destination}"
            )
        self.direction = direction.normalize()

    def __repr__(self) -> str:
        return f"Ray(origin={self.origin}, direction={self.direction})"