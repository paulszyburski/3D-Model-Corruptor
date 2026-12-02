import trimesh
import numpy as np


def load_model(path):
    mesh = trimesh.load_scene(path, process=False)

    return mesh

if __name__ == "__main__":
    load_model("test_torus.obj")