from pathlib import Path


def scan_directory(path: str) -> dict:
    """Scan a directory and return file statistics."""
    root_path = Path(path)
    file_count = 0
    total_bytes = 0
    extensions = {}
    ignored_dirs = {'__pycache__', '.git', '.venv'}

    for item in root_path.rglob("*"):
        if any(part in ignored_dirs for part in item.parts):
            continue
        if item.is_file():
            file_count += 1
            total_bytes += item.stat().st_size

            ext = item.suffix if item.suffix else ""
            extensions[ext] = extensions.get(ext, 0) + 1

    return {
        "file_count": file_count,
        "total_bytes": total_bytes,
        "extensions": extensions
    }
