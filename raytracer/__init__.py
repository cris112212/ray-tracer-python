"""Ray tracer package — OOP Phong shading engine written from scratch."""

from .vector import Vector3D
from .point import Point3D
from .color import ColorRGB
from .material import PhongMaterial
from .light import PointLight
from .ray import Ray, CoincidentPointsError
from .plane import Plane, ColinearPointsError
from .face import TriangularFace
from .camera import Camera
from .image import Image
from .matrix import Matrix
from .transform import Transform
from .engine import RayTracer

__all__ = [
    "Vector3D", "Point3D", "ColorRGB", "PhongMaterial",
    "PointLight", "Ray", "Plane", "TriangularFace",
    "Camera", "Image", "Matrix", "Transform", "RayTracer",
    "CoincidentPointsError", "ColinearPointsError",
]