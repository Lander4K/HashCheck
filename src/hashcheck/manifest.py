from pathlib import Path
from hashcheck.hasher import calculate_hash

def create_manifest(path):
    path = Path(path)
    manifest = {}

    if path.is_file():
        manifest[path] = calculate_hash(path)
    elif path.is_dir():
        for item in path.rglob("*"):
            if item.is_file():
                manifest[item] = calculate_hash(item)

    return manifest


def verify_manifest():
    pass