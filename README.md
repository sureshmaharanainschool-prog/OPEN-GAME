# ⛏️ Minecraft (Python + HTML5)

A 3D Voxel Minecraft clone created **only with Python and HTML5 (WebGL / Canvas / Web Audio)**. No external pip libraries required!

---

## 🌟 Highlights & Features

- **Built with Python & HTML5**:
  - **Python Backend (`server.py`, `main.py`)**: Uses Python's built-in `http.server` to host the game, serve assets, and provide REST endpoints (`/api/save`, `/api/load`, `/api/reset`) to persist your world to `world_save.json`.
  - **HTML5 WebGL Client (`index.html`)**: Rich 3D voxel sandbox engine with first-person pointer-lock controls, AABB collision physics, and 60 FPS rendering.
- **Procedural 16x16 Pixel-Art Textures**:
  - Dynamically drawn using HTML5 Canvas (`NearestFilter`).
  - Blocks included: **Grass, Dirt, Stone, Cobblestone, Oak Wood, Oak Leaves, Oak Planks, Sand, Glass, Bricks, Diamond Block, Gold, Iron, TNT, Glowstone, Coal Ore, Diamond Ore, Bedrock, and Water**.
- **Infinite Procedural World Generation**:
  - Custom Perlin Noise heightmaps creating rolling hills, sand beaches, water levels, and deep stone layers.
  - Natural oak tree placement with wood trunks and leaf canopies.
  - Underground ore veins (Coal, Iron, Diamond).
- **Interactive Building & Mining**:
  - **Left Click**: Mine / break targeted block (with particle burst debris and crunchy audio).
  - **Right Click**: Place selected block from hotbar against targeted face.
  - **TNT Explosions**: Break or place TNT to trigger explosive block destruction!
  - **Bedrock Barrier**: Indestructible bottom layer.
- **Procedural Sound Synthesizer (Web Audio API)**:
  - Procedural sound effects generated in real-time (footsteps, block crunch, pop placement, TNT explosion). Zero external MP3/WAV files needed!
- **Day / Night Cycle**:
  - Dynamic sun & moon orbiting overhead with sunrise/sunset sky transitions and atmospheric fog.
  - Floating 3D cloud layer drifting across the sky.
- **Creative & Survival Modes**:
  - Press **`F`** to toggle **Creative Flying Mode** (fly freely with Space & Shift).
- **Minecraft HUD & Debug Screen**:
  - Crosshair, 9-slot Hotbar, Health hearts, Hunger drumsticks, and 3D in-hand block preview.
  - Press **`F3`** for Minecraft coordinates (X, Y, Z), FPS, look direction, and biome info.
- **World Persistence**:
  - Save & Load your world at any time through the in-game Pause menu (`ESC`), syncing directly with the Python server!

---

## 🚀 Quick Start

### 1. Launch the Game
Open a terminal in this directory (`c:\suresh`) and run:

```bash
python main.py
```
*(or `python server.py`)*

The server will start on `http://localhost:8000` and automatically open your default web browser!

---

## 🎮 Controls

| Action | Control |
|---|---|
| **Look Around** | Mouse (Click canvas to lock cursor, `ESC` to unlock) |
| **Move** | `W`, `A`, `S`, `D` |
| **Jump** | `Space` |
| **Sneak / Descend** | `Left Shift` |
| **Mine / Break Block** | `Left Click` |
| **Place Block** | `Right Click` |
| **Select Hotbar Slot** | Keys `1` – `9` or Mouse Scroll Wheel |
| **Toggle Creative Flying** | `F` |
| **Ascend / Descend (Flying)** | `Space` / `Shift` |
| **Debug Info (F3)** | `F3` |
| **Pause / Menu** | `ESC` |

---

## 📁 Project Structure

```
c:\suresh\
├── server.py        # Python HTTP server & World Save/Load REST API
├── main.py          # Quick launcher entry point
├── index.html       # Complete HTML5 3D voxel game client
├── README.md        # Documentation and controls guide
└── world_save.json  # Auto-generated when you save your world
```
