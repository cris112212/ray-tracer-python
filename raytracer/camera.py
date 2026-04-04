# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Perspective camera: maps pixel coordinates to world-space rays."""

from .matrix import Matrix
from .point import Point3D
from .vector import Vector3D


class Camera:
    """
    A perspective (pinhole) camera.

    Defines a local coordinate frame from position, look-at, and up vectors,
    then maps each pixel (row, col) to a 3-D point on the projection plane in
    world coordinates.

    Parameters
    ----------
    position       : eye position in world space
    look_at        : target point the camera faces
    up             : approximate up direction (Gram-Schmidt orthogonalised)
    focal_distance : distance from eye to projection plane
    plane_width    : physical width of the projection rectangle
    plane_height   : physical height of the projection rectangle
    h_res          : horizontal pixel resolution
    v_res          : vertical pixel resolution
    """

    def __init__(
        self,
        position: Point3D,
        look_at: Point3D,
        up: Vector3D,
        focal_distance: float,
        plane_width: float,
        plane_height: float,
        h_res: int,
        v_res: int,
    ):
        self.position = position
        self.h_res = h_res
        self.v_res = v_res

        # Build orthonormal camera frame
        z_axis = (look_at - position).normalize()
        y_axis = (up + z_axis * (-1.0 * up.dot(z_axis))).normalize()
        x_axis = z_axis.cross(y_axis)

        self._x = x_axis
        self._y = y_axis
        self._z = z_axis

        self._px_w = plane_width / h_res   # horizontal pixel pitch
        self._px_h = plane_height / v_res  # vertical pixel pitch

        # Top-left pixel centre in camera-local coordinates
        self._tl_x = -plane_width / 2.0 + self._px_w / 2.0
        self._tl_y =  plane_height / 2.0 - self._px_h / 2.0
        self._tl_z =  focal_distance

        # 4×4 camera-to-world matrix
        m = Matrix(4, 4)
        m.set_col(1, [x_axis.x, x_axis.y, x_axis.z, 0.0])
        m.set_col(2, [y_axis.x, y_axis.y, y_axis.z, 0.0])
        m.set_col(3, [z_axis.x, z_axis.y, z_axis.z, 0.0])
        m.set_col(4, [position.x, position.y, position.z, 1.0])
        self._matrix = m

    def _local_to_world(self, p: Point3D) -> Point3D:
        """Transform a point from camera-local to world coordinates."""
        col = Matrix(4, 1)
        col.set_col(1, [p.x, p.y, p.z, 1.0])
        w_col = self._matrix * col
        w = w_col.get(4, 1)
        return Point3D(
            w_col.get(1, 1) / w,
            w_col.get(2, 1) / w,
            w_col.get(3, 1) / w,
        )

    def get_pixel_world(self, row: int, col: int) -> Point3D:
        """
        Return the world-space position of the centre of pixel (row, col).

        Indices are 1-based, row 1 is the top row.
        """
        local = Point3D(
            self._tl_x + (col - 1) * self._px_w,
            self._tl_y - (row - 1) * self._px_h,
            self._tl_z,
        )
        return self._local_to_world(local)