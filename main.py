from pathlib import Path

from core.load import load_model
from core.analyzer import MeshAnalyzer
from core.corruptor import MeshCorruptor


SUPPORTED_EXTENSIONS = {".obj", ".stl", ".3mf"}


def main():
    input_folder = Path("original_models")
    output_folder = Path("corrupted_models")
    output_folder.mkdir(exist_ok=True)

    for model_path in input_folder.iterdir():
        extension = model_path.suffix

        mesh = load_model(model_path).to_mesh()
        damaged = MeshCorruptor(mesh, seed=42, intensity=0.01).corrupt()

        print(f"Analyzing {model_path.name}:")
        print("Original:", MeshAnalyzer(mesh).analyze())
        print("Corrupted:", MeshAnalyzer(damaged).analyze())


        output_path = output_folder / f"{model_path.stem}_corrupted{model_path.suffix}"
        damaged.export(output_path)

        print(f"Saved {output_path}\n")


if __name__ == "__main__":
    main()
