# Blender Add-on: Skybox

A Blender add-on that renders the 6 cube faces needed for a WebGL `TextureCube` skybox.

It creates 6 cameras (one per axis direction: ±X, ±Y, ±Z) with a 90° field of view, renders each face at a configurable resolution, and exports the images as PNG or WebP. It can also generate a standalone HTML page with a WebGL 2 viewer to preview the skybox interactively.

## Features

- Generates 6 orthogonal cameras in a dedicated "SkyboxCameras" collection
- Configurable render resolution and image format (PNG / WebP with quality slider)
- One-click rendering of all 6 faces into a `//Skybox/` folder
- Quick camera selector buttons in the 3D Viewport sidebar
- Generates an HTML/WebGL 2 preview page for the rendered skybox

## Release notes

### v1.3.0

Initial public version. Renders 6 cube-map faces for WebGL skyboxes, supports PNG and WebP export, and includes an interactive HTML preview generator.
