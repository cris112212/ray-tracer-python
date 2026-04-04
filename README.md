# Ray Tracer — Phong Shading Engine in Python

A physically-inspired ray tracer built entirely from scratch in Python, using only the standard library. Implements Phong reflection, hard shadows, perspective projection, and affine 3-D transformations as a fully object-oriented system.

---

## Features

- **Pure Python** — no NumPy or external rendering libraries; all linear algebra is hand-implemented
- **Phong shading** — ambient + diffuse (Lambertian) + specular reflection with configurable shininess
- **Hard shadows** — shadow rays cast from each surface point toward every light source
- **Ray–triangle intersection** — Möller–Trumbore approach via Cramer's rule (3×3 determinant)
- **Perspective camera** — configurable position, look-at, up vector, field of view, and resolution
- **Affine transforms** — translation, scaling, rotation (X/Y/Z), shearing applied to geometry
- **PPM output** — renders to the portable P3 PPM format, viewable in GIMP, IrfanView, etc.

---

## Architecture

```
raytracer/
├── vector.py      ← Vector3D: dot, cross, normalize, scalar multiply
├── point.py       ← Point3D: point + vector, point − point
├── color.py       ← ColorRGB: [0,1]-clamped RGB, add, multiply
├── material.py    ← PhongMaterial: ambient + diffuse + specular shading
├── light.py       ← PointLight: position + three intensity channels
├── ray.py         ← Ray: origin + normalised direction
├── matrix.py      ← Matrix: determinant, multiplication, column/row access
├── plane.py       ← Plane: 3-vertex definition, ray–triangle intersection
├── face.py        ← TriangularFace: Plane + PhongMaterial (inheritance)
├── camera.py      ← Camera: pixel → world-space ray mapping
├── image.py       ← Image: 2-D pixel grid, PPM export
├── transform.py   ← Transform: 4×4 homogeneous transform matrix
└── engine.py      ← RayTracer: scene traversal, shading, render loop
render.py          ← CLI entry point with built-in demo scenes
```

---

## How It Works

### Ray Casting

For each pixel (row, col):
1. Compute the pixel's world-space position using the camera matrix
2. Cast a ray from the eye through that pixel
3. Test the ray against all triangular faces via the intersection method
4. Select the nearest hit (minimum t)
5. Shade the surface point using Phong illumination
6. Write the resulting colour to the image

### Phong Reflection

For each light source at intersection point **P** with surface normal **n**:

$$I = k_a \cdot I_a + k_d \cdot I_d \cdot (\mathbf{n} \cdot \mathbf{l}) + k_s \cdot I_s \cdot (\mathbf{v} \cdot \mathbf{r})^{\text{shininess}}$$

Where:
- **l** = unit vector from P toward the light
- **v** = unit vector from P toward the eye
- **r** = reflection of l about n: **r** = −**l** + 2(**n**·**l**)**n**

### Shadow Testing

Before computing diffuse and specular terms, a shadow ray is cast from the surface point toward the light. If any other triangle intersects the shadow ray at distance < light distance, only the ambient term is returned.

### Ray–Triangle Intersection

Given ray **P** + t**d** and triangle vertices A, B, C:

$$\begin{bmatrix} B-A & C-A & -d \end{bmatrix} \begin{bmatrix} \beta \\ \gamma \\ t \end{bmatrix} = P - A$$

Solved by Cramer's rule using the hand-implemented `Matrix.det()` method. The intersection is valid when t > 0 and β, γ, 1−β−γ ∈ [0, 1].

---

## Usage

```bash
# Render the default scene at 200×160
python render.py

# Higher resolution
python render.py --width 640 --height 480 --output scene.ppm

# Single-triangle test scene
python render.py --scene triangle --width 300 --height 300

# Convert PPM to PNG with ImageMagick
magick output.ppm output.png
```

Use the library directly:

```python
from raytracer import (
    Vector3D, Point3D, ColorRGB, PhongMaterial,
    PointLight, TriangularFace, Camera, RayTracer,
)

mat = PhongMaterial(
    k_ambient  = ColorRGB(0.1, 0.0, 0.0),
    k_diffuse  = ColorRGB(0.8, 0.1, 0.1),
    k_specular = ColorRGB(0.5, 0.5, 0.5),
    shininess  = 64.0,
)
face = TriangularFace(Point3D(-1,-1,5), Point3D(1,-1,5), Point3D(0,1,5), mat)

camera = Camera(
    position=Point3D(0,0,0), look_at=Point3D(0,0,5),
    up=Vector3D(0,1,0), focal_distance=1.0,
    plane_width=2.0, plane_height=1.5, h_res=320, v_res=240,
)

tracer = RayTracer(faces=[face], lights=[...], camera=camera, background=ColorRGB(0,0,0))
image  = tracer.render()
image.save_ppm("output.ppm")
```

---

## Tech Stack

- **Python 3.x** — pure standard library (`math`, `io`, `argparse`)
- No NumPy, no graphics frameworks — all matrix operations hand-coded

---

## Background

Developed for **Programação Orientada a Objectos (POO)** — Object-Oriented Programming (1st year, 2nd semester). The project was structured in phases:

1. **Phase 1** — 3-D vectors, points, rays, and colour classes
2. **Phase 2** — Plane and triangle intersection; Phong material and point lights
3. **Phase 3** — Perspective camera, full render loop, image output
4. **Extension** — Affine transformations (translation, scaling, rotation, shearing)