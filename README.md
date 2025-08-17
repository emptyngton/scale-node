# Scale Node (ComfyUI) — Lapiro Aspect Ratio

A simple ComfyUI custom node that lets you pick common aspect-ratio presets (or use custom values) and outputs a width and height pair. Useful for quickly switching between portrait/landscape/ultrawide sizes without mental math.

## Features
- **Presets**: 13:19 civit, 2:3 portrait, 16:9 landscape, and ultrawide options
- **Custom mode**: Use your own width/height
- **Swap**: Flip width/height with a toggle

## Installation
- Copy or clone this folder into your ComfyUI custom nodes directory:
  - Recommended path: `ComfyUI/custom_nodes/lapiro_nodes`
- Restart ComfyUI

If you already have this somewhere else (e.g., `ComfyUI/Nodes/lapiro_nodes`), you can keep using that path as long as ComfyUI loads the node.

## Node
- **Class**: `LapiroAspectRatio`
- **Category**: `Lapiro`
- **Inputs**:
  - `aspect_ratio`: dropdown with presets plus `custom`
  - `width`: integer (default 1024)
  - `height`: integer (default 1024)
  - `swap_dimensions`: `Off`/`On`
- **Outputs**:
  - `width` (INT), `height` (INT)

## Usage
1. Add the node `Lapiro Aspect Ratio` from the `Lapiro` category
2. Select a preset or choose `custom`
3. Optionally set `swap_dimensions` to flip width/height
4. Connect outputs to downstream nodes (e.g., samplers or image generation nodes)

## Repository
- GitHub: [`https://github.com/emptyngton/scale-node`](https://github.com/emptyngton/scale-node)

## Notes
- No extra dependencies beyond what ComfyUI typically provides. `torch` is imported from the ComfyUI environment.
- You can rename the folder if you like, just make sure the package layout stays intact (the `__init__.py` exposes the node class via `NODE_CLASS_MAPPINGS`).
