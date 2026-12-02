# 3D Model Corruptor

The algorythm only serves the .obj files

## Setup

### Set up a virtual env

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
```

### Install the requirements

```bash
pip install -r requirements.txt
```

## Corruption types

- **Duplicate faces** adds copies of selected triangles in the same place
- **Degenerate faces** collapses selected triangles to zero area
- **Remove faces** deletes selected triangles

## Usage

1. Put your `.obj` files directly in `original_models/`.
2. Set `intensity` in `main.py`. The default, `0.01`, targets 1% of faces, rounded down.
3. Run `python main.py` from the project root. The corrupted models are saved in `corrupted_models/`.
