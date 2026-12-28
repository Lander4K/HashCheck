import hashlib

def calculate_hash(file_path):
    with open(file_path, 'rb') as file:
        hasher = hashlib.sha256()
        chunk = file.read(4096)

        while chunk: 
            hasher.update(chunk)
            chunk = file.read(4096)

        return hasher.hexdigest()
