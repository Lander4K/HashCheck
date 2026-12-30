from pathlib import Path
from hashcheck.hasher import calculate_hash
import json

def create_manifest(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"No existe la ruta: {path}")
    
    manifest = {}

    if path.is_file():
        manifest[str(path.name)] = calculate_hash(path)
    elif path.is_dir(): 
        for item in path.rglob("*"):
            if item.is_file():
                manifest[str(item.relative_to(path))] = calculate_hash(item)
    else: 
        raise ValueError(f"La ruta {path} no es un archivo ni una carpeta.")
    return manifest

def save_manifest(manifest, output_path):
    with open(output_path, 'w', encoding='utf-8') as file:
        json.dump(manifest, file, indent=4)

def load_manifest(path):
    with open(path, 'r', encoding='utf-8') as file:
        manifest = json.load(file)

    return manifest

def verify_manifest(manifest, root_path):
    results = {
        "unchanged": [],
        "modified": [],
        "missing": [],
        "invalid": []
    }

    for file_path in manifest:
        full_path = root_path / file_path 

        if not full_path.exists():
            results["missing"].append(file_path)
        elif not full_path.is_file():
            results["invalid"].append(file_path)
        else:
            original_hash = manifest[file_path]
            current_hash = calculate_hash(full_path)

            if current_hash != original_hash:
                results["modified"].append(file_path)
            else:
                results["unchanged"].append(file_path)

    return results