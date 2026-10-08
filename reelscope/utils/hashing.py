import hashlib
from pathlib import Path

def sha256_file(path, chunk_size=1024*1024):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)
    return h.hexdigest()
