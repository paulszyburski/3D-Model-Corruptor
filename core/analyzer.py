

class MeshAnalyzer:
    def __init__(self, mesh):
        self.mesh = mesh

    def analyze(self):
        vertex_count = self.get_vertex_count()
        face_count = self.get_face_count()
        watertight = self.is_watertight()
        connected_components = self.get_connected_components()
        duplicate_faces = self.count_duplicate_faces()
        degenerate_faces = self.count_degenerate_faces()
        return {
            "vertex_count": vertex_count,
            "face_count": face_count,
            "watertight": watertight,
            "connected_components": connected_components,
            "duplicate_faces": duplicate_faces,
            "degenerate_faces": degenerate_faces

        }

    def get_vertex_count(self):
        return len(self.mesh.vertices)

    def get_face_count(self):
        return len(self.mesh.faces)

    def is_watertight(self):
        return self.mesh.is_watertight

    def count_degenerate_faces(self, cutoff=0.00001):
        degenerate_triangles = 0
        for area in self.mesh.area_faces:
            if area <= cutoff:
                degenerate_triangles += 1
        return degenerate_triangles

    def count_duplicate_faces(self):
        unique_faces = set()
        for triangle in self.mesh.triangles:
            corners = tuple(sorted(tuple(vertex) for vertex in triangle))
            unique_faces.add(corners)

        return len(self.mesh.faces) - len(unique_faces)

    def get_connected_components(self):
        return len(self.mesh.split(only_watertight=False))
