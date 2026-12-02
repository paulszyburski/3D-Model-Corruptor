import random

import numpy as np


class MeshCorruptor:
    def __init__(self, mesh, seed=0, intensity=0.1):
        self.mesh = mesh
        self.seed = seed
        self.intensity = intensity

    def corrupt(self, kinds=None):
        operations = {
            "duplicate_faces": self.duplicate_faces,
            "create_intersections": self.create_intersections,
            "create_degenerate_faces": self.create_degenerate_faces,
            "disconnect_components": self.disconnect_components,
            "remove_faces": self.remove_faces,
        }

        rng = random.Random(self.seed)
        face_count = len(self.mesh.faces)
        target_count = int(face_count * self.intensity)
        if kinds is None:
            kinds = list(operations)
        elif isinstance(kinds, str):
            kinds = [kinds]

        targets = {}
        for kind in kinds:
            targets[kind] = []

        enabled_kinds = list(targets)
        selected_faces = rng.sample(range(face_count), target_count)
        for face_index in selected_faces:
            kind = rng.choice(enabled_kinds)
            targets[kind].append(face_index)

        damaged = self.mesh.copy()
        
        for kind, operation in operations.items():
            face_indices = targets.get(kind)
            if face_indices:
                operation(damaged, face_indices)

        return damaged

    def remove_faces(self, mesh, face_indices):
        keep = np.ones(len(mesh.faces), dtype=bool)
        for face_index in face_indices:
            keep[face_index] = False
        mesh.update_faces(keep)
        mesh.remove_unreferenced_vertices()

    def duplicate_faces(self, mesh, face_indices):
        mesh.faces = np.concatenate((mesh.faces, mesh.faces[face_indices]))

    def create_intersections(self, mesh, face_indices):
        pass #Fill it out later

    def create_degenerate_faces(self, mesh, face_indices):
        for face_index in face_indices:
            face = mesh.faces[face_index]
            face[2] = face[1]

    def disconnect_components(self, mesh, face_indices):
        new_vertices = []
        face_updates = []
        vertex_count = len(mesh.vertices)

        pass#Fill out later
