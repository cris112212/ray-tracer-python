# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""
Example scene renderer.

Defines a simple scene (two triangles forming a coloured rectangle) with one
point light, renders it at the specified resolution, and saves a PPM file.

Usage:
    python render.py                          # default 200×160, output.ppm
    python render.py --width 400 --height 320 --output scene.ppm
    python render.py --scene cornell           # Cornell-box-like scene (more faces)

PPM files can be opened with GIMP, IrfanView, or converted with ImageMagick:
    magick output.ppm output.png
"""

import argparse
from raytracer import (
    Vector3D, Point3D, ColorRGB, PhongMaterial,
    PointLight, TriangularFace, Camera, RayTracer,
)


# ---------------------------------------------------------------------------
# Material presets
# ---------------------------------------------------------------------------

def red_matte() -> PhongMaterial:
    return PhongMaterial(
        k_ambient  = ColorRGB(0.1, 0.0, 0.0),
        k_diffuse  = ColorRGB(0.8, 0.1, 0.1),
        k_specular = ColorRGB(0.3, 0.3, 0.3),
        shininess  = 32.0,
    )

def blue_shiny() -> PhongMaterial:
    return PhongMaterial(
        k_ambient  = ColorRGB(0.0, 0.0, 0.1),
        k_diffuse  = ColorRGB(0.1, 0.1, 0.8),
        k_specular = ColorRGB(0.8, 0.8, 0.8),
        shininess  = 128.0,
    )

def green_matte() -> PhongMaterial:
    return PhongMaterial(
        k_ambient  = ColorRGB(0.0, 0.1, 0.0),
        k_diffuse  = ColorRGB(0.1, 0.7, 0.1),
        k_specular = ColorRGB(0.2, 0.2, 0.2),
        shininess  = 16.0,
    )

def white_matte() -> PhongMaterial:
    return PhongMaterial(
        k_ambient  = ColorRGB(0.1, 0.1, 0.1),
        k_diffuse  = ColorRGB(0.8, 0.8, 0.8),
        k_specular = ColorRGB(0.1, 0.1, 0.1),
        shininess  = 4.0,
    )


# ---------------------------------------------------------------------------
# Scene builders
# ---------------------------------------------------------------------------

def build_simple_scene():
    """
    Two coloured rectangles (4 triangles) on a white floor with one point light.
    """
    faces = [
        # Red rectangle — left panel
        TriangularFace(Point3D(-2, 0, 5), Point3D(-1, 0, 5), Point3D(-1, 2, 5), red_matte()),
        TriangularFace(Point3D(-2, 0, 5), Point3D(-1, 2, 5), Point3D(-2, 2, 5), red_matte()),

        # Blue rectangle — right panel
        TriangularFace(Point3D(0, 0, 5), Point3D(1, 0, 5), Point3D(1, 2, 5), blue_shiny()),
        TriangularFace(Point3D(0, 0, 5), Point3D(1, 2, 5), Point3D(0, 2, 5), blue_shiny()),

        # White floor
        TriangularFace(Point3D(-3, 0, 3), Point3D(3, 0, 3), Point3D(3, 0, 8), white_matte()),
        TriangularFace(Point3D(-3, 0, 3), Point3D(3, 0, 8), Point3D(-3, 0, 8), white_matte()),
    ]

    lights = [
        PointLight(
            position           = Point3D(0, 4, 2),
            ambient_intensity  = ColorRGB(0.1, 0.1, 0.1),
            diffuse_intensity  = ColorRGB(0.9, 0.9, 0.9),
            specular_intensity = ColorRGB(1.0, 1.0, 1.0),
        )
    ]

    return faces, lights


def build_triangle_scene():
    """
    Single green triangle for quick testing.
    """
    faces = [
        TriangularFace(
            Point3D(-1, -1, 5), Point3D(1, -1, 5), Point3D(0, 1, 5),
            green_matte(),
        )
    ]
    lights = [
        PointLight(
            position           = Point3D(0, 3, 2),
            ambient_intensity  = ColorRGB(0.1, 0.1, 0.1),
            diffuse_intensity  = ColorRGB(0.8, 0.8, 0.8),
            specular_intensity = ColorRGB(1.0, 1.0, 1.0),
        )
    ]
    return faces, lights


SCENES = {
    "simple":   build_simple_scene,
    "triangle": build_triangle_scene,
}


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Phong ray tracer — renders a scene to a PPM file"
    )
    parser.add_argument("--width",  type=int,   default=200,        help="Image width in pixels")
    parser.add_argument("--height", type=int,   default=160,        help="Image height in pixels")
    parser.add_argument("--output", type=str,   default="output.ppm", help="Output PPM filename")
    parser.add_argument(
        "--scene",
        choices=list(SCENES.keys()),
        default="simple",
        help="Which built-in scene to render",
    )
    args = parser.parse_args()

    faces, lights = SCENES[args.scene]()

    camera = Camera(
        position       = Point3D(0, 1, 0),
        look_at        = Point3D(0, 1, 5),
        up             = Vector3D(0, 1, 0),
        focal_distance = 1.0,
        plane_width    = 2.0,
        plane_height   = 2.0 * args.height / args.width,
        h_res          = args.width,
        v_res          = args.height,
    )

    tracer = RayTracer(
        faces      = faces,
        lights     = lights,
        camera     = camera,
        background = ColorRGB(0.05, 0.05, 0.1),
    )

    print(f"Rendering '{args.scene}' scene at {args.width}×{args.height}...")
    image = tracer.render(verbose=True)
    image.save_ppm(args.output)
    print(f"Done → {args.output}")


if __name__ == "__main__":
    main()