# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Affine 3-D transformations (translation, scaling, rotation, shearing)."""

import math
from .matrix import Matrix
from .vector import Vector3D
from .point import Point3D
from .face import TriangularFace


class Transform:
    """
    4×4 homogeneous transformation matrix (starts as identity).

    Chain transformations by calling methods in sequence:
        t = Transform().translation(v).rotation_y(angle)
        new_face = t.apply_to_face(face)
    """

    def __init__(self):
        self._m = Matrix(4, 4)
        for i in range(1, 5):
            self._m.set(i, i, 1.0)

    def __repr__(self) -> str:
        return repr(self._m)

    def apply_to_face(self, face: TriangularFace) -> TriangularFace:
        """Return a new TriangularFace with all three vertices transformed."""
        return TriangularFace(
            self._transform_point(face.p1),
            self._transform_point(face.p2),
            self._transform_point(face.p3),
            face.material,
        )

    def _transform_point(self, p: Point3D) -> Point3D:
        col = Matrix(4, 1)
        col.set_col(1, [p.x, p.y, p.z, 1.0])
        result = self._m * col
        return Point3D(result.get(1, 1), result.get(2, 1), result.get(3, 1))

    # ------------------------------------------------------------------
    # Transformations (each replaces the current matrix)
    # ------------------------------------------------------------------

    def translation(self, v: Vector3D) -> "Transform":
        """Set this transform to a translation by vector *v*."""
        self._m.set_row(1, [1, 0, 0, v.x])
        self._m.set_row(2, [0, 1, 0, v.y])
        self._m.set_row(3, [0, 0, 1, v.z])
        self._m.set_row(4, [0, 0, 0, 1])
        return self

    def scaling(self, sx: float, sy: float, sz: float) -> "Transform":
        """Set this transform to a non-uniform scaling."""
        self._m.set_row(1, [sx, 0,  0,  0])
        self._m.set_row(2, [0,  sy, 0,  0])
        self._m.set_row(3, [0,  0,  sz, 0])
        self._m.set_row(4, [0,  0,  0,  1])
        return self

    def rotation_x(self, angle: float) -> "Transform":
        """Set this transform to a rotation about the X-axis by *angle* radians."""
        c, s = math.cos(angle), math.sin(angle)
        self._m.set_row(1, [1, 0,  0, 0])
        self._m.set_row(2, [0, c, -s, 0])
        self._m.set_row(3, [0, s,  c, 0])
        self._m.set_row(4, [0, 0,  0, 1])
        return self

    def rotation_y(self, angle: float) -> "Transform":
        """Set this transform to a rotation about the Y-axis by *angle* radians."""
        c, s = math.cos(angle), math.sin(angle)
        self._m.set_row(1, [ c, 0, s, 0])
        self._m.set_row(2, [ 0, 1, 0, 0])
        self._m.set_row(3, [-s, 0, c, 0])
        self._m.set_row(4, [ 0, 0, 0, 1])
        return self

    def rotation_z(self, angle: float) -> "Transform":
        """Set this transform to a rotation about the Z-axis by *angle* radians."""
        c, s = math.cos(angle), math.sin(angle)
        self._m.set_row(1, [c, -s, 0, 0])
        self._m.set_row(2, [s,  c, 0, 0])
        self._m.set_row(3, [0,  0, 1, 0])
        self._m.set_row(4, [0,  0, 0, 1])
        return self

    def shearing(
        self,
        sxy: float, sxz: float,
        syx: float, syz: float,
        szx: float, szy: float,
    ) -> "Transform":
        """Set this transform to a shearing matrix."""
        self._m.set_row(1, [1,   sxy, sxz, 0])
        self._m.set_row(2, [syx, 1,   syz, 0])
        self._m.set_row(3, [szx, szy, 1,   0])
        self._m.set_row(4, [0,   0,   0,   1])
        return self