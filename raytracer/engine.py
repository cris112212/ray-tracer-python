# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Ray tracer engine: casts rays through the scene and shades each pixel."""

from .color import ColorRGB
from .face import TriangularFace
from .light import PointLight
from .camera import Camera
from .image import Image
from .ray import Ray


class RayTracer:
    """
    Phong ray tracer.

    Shoots one ray per pixel from the camera eye through the projection plane,
    finds the nearest intersecting triangle, and computes its Phong colour.
    Hard shadows are computed by casting a shadow ray toward each light source.

    Parameters
    ----------
    faces      : list of TriangularFace objects that make up the scene geometry
    lights     : list of PointLight sources
    camera     : Camera defining viewpoint and image plane
    background : ColorRGB used when a ray hits no geometry
    """

    def __init__(
        self,
        faces: list,
        lights: list,
        camera: Camera,
        background: ColorRGB,
    ):
        self.faces = faces
        self.lights = lights
        self.camera = camera
        self.background = background

    # ------------------------------------------------------------------
    # Intersection helpers
    # ------------------------------------------------------------------

    def _nearest_hit(self, candidates: list):
        """
        From a list of (face, point, t) tuples, return the one with smallest t.
        """
        best = min(candidates, key=lambda x: x[2])
        return best[0], best[1]  # face, point

    def _visible_face(self, ray: Ray):
        """
        Return (True, face, point) for the nearest intersecting face,
        or (False, None, None) if the ray misses all geometry.
        """
        hits = []
        for face in self.faces:
            hit, point, t = face.intersect_triangle(ray)
            if hit:
                hits.append((face, point, t))

        if not hits:
            return False, None, None

        face, point = self._nearest_hit(hits)
        return True, face, point

    def _in_shadow(self, point, light: PointLight, origin_face: TriangularFace) -> bool:
        """
        Return True if *point* is in shadow with respect to *light*.

        Casts a ray from *point* toward the light and checks whether any
        other face intersects before the light position is reached.
        """
        shadow_ray = Ray(point, light.position)
        distance = (light.position - point).length()

        for face in self.faces:
            if face is origin_face:
                continue
            hit, _, t = face.intersect_triangle(shadow_ray)
            if hit and t < distance:
                return True
        return False

    def _shade(self, face: TriangularFace, point) -> ColorRGB:
        """Compute the Phong colour at *point* on *face* under all lights."""
        total = ColorRGB(0.0, 0.0, 0.0)
        view_dir = (self.camera.position - point).normalize()

        for light in self.lights:
            light_dir = (light.position - point).normalize()
            shadow = self._in_shadow(point, light, face)
            color = face.material.shade(light, light_dir, face.normal, view_dir, shadow)
            total = total + color

        return total

    # ------------------------------------------------------------------
    # Main render loop
    # ------------------------------------------------------------------

    def render(self, verbose: bool = True) -> Image:
        """
        Render the scene and return an Image.

        Parameters
        ----------
        verbose : if True, print progress (current row / total rows)
        """
        h = self.camera.v_res
        w = self.camera.h_res
        result = Image(h, w)
        eye = self.camera.position

        for row in range(1, h + 1):
            if verbose:
                print(f"  row {row}/{h}", end="\r", flush=True)
            for col in range(1, w + 1):
                pixel_pos = self.camera.get_pixel_world(row, col)
                ray = Ray(eye, pixel_pos)
                hit, face, point = self._visible_face(ray)
                color = self._shade(face, point) if hit else self.background
                result.set_pixel(row, col, color)

        if verbose:
            print(f"  Render complete ({h}×{w} pixels)")
        return result