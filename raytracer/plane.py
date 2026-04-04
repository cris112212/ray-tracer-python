# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Triangular plane defined by three vertices, with ray–triangle intersection."""

from .matrix import Matrix
from .ray import Ray
from .point import Point3D

_TOLERANCE = 1e-10


class ColinearPointsError(Exception):
    """Raised when three colinear points are used to define a plane."""


class Plane:
    """
    A plane defined by three non-colinear vertices.

    The outward normal is computed as:
        n = normalize((P2 − P1) × (P3 − P1))

    Raises
    ------
    ColinearPointsError
        If the three points are colinear (cross-product length ≈ 0).
    """

    def __init__(self, p1: Point3D, p2: Point3D, p3: Point3D):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

        v12 = p2 - p1
        v13 = p3 - p1
        cross = v12.cross(v13)
        if cross.length() < _TOLERANCE:
            raise ColinearPointsError(f"Points are colinear: {p1}, {p2}, {p3}")
        self.normal = cross.normalize()

    def __repr__(self) -> str:
        return f"Plane({self.p1}, {self.p2}, {self.p3})"

    def intersect_triangle(self, ray: Ray):
        """
        Möller–Trumbore–style ray–triangle intersection via Cramer's rule.

        Solves:
            P + t·d = A + βB + γC   (P = ray origin, d = ray direction)

        Returns
        -------
        (True, intersection_point, t)   if the ray hits the triangle (t > 0)
        (False, None, None)             otherwise
        """
        ax, ay, az = self.p1.x, self.p1.y, self.p1.z
        bx, by, bz = self.p2.x, self.p2.y, self.p2.z
        cx, cy, cz = self.p3.x, self.p3.y, self.p3.z
        vx, vy, vz = ray.direction.x, ray.direction.y, ray.direction.z
        px, py, pz = ray.origin.x, ray.origin.y, ray.origin.z

        A = Matrix(3, 3)
        A.set_col(1, [bx - ax, by - ay, bz - az])
        A.set_col(2, [cx - ax, cy - ay, cz - az])
        A.set_col(3, [-vx, -vy, -vz])

        det_A = A.det()
        if abs(det_A) < _TOLERANCE:
            return False, None, None

        # t parameter (distance along ray)
        A_t = A.copy(); A_t.set_col(3, [px - ax, py - ay, pz - az])
        t = A_t.det() / det_A
        if t < 0.0:
            return False, None, None

        # β barycentric coordinate
        A_b = A.copy(); A_b.set_col(1, [px - ax, py - ay, pz - az])
        beta = A_b.det() / det_A
        if not (0.0 <= beta <= 1.0):
            return False, None, None

        # γ barycentric coordinate
        A_g = A.copy(); A_g.set_col(2, [px - ax, py - ay, pz - az])
        gamma = A_g.det() / det_A
        if not (0.0 <= gamma <= 1.0):
            return False, None, None

        # α = 1 − β − γ must also be in [0, 1]
        alpha = 1.0 - beta - gamma
        if not (0.0 <= alpha <= 1.0):
            return False, None, None

        # Reconstruct intersection point from barycentric coordinates
        v_ab = self.p2 - self.p1
        v_ac = self.p3 - self.p1
        intersection = self.p1 + v_ab * beta + v_ac * gamma
        return True, intersection, t