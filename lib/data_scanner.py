"""
SFS-OS Data Scanner
Scans a data directory and returns a manifest dict mapping data types to file paths.
Handles business/ and personal/ subdirectories independently.

Usage:
    from lib.data_scanner import scan
    manifest = scan("/abs/path/to/data/personal")
    # Returns: {"csv": [...], "text": [...], "json": [...], "pdf": [], "image": [], "video": []}
"""
import os

EXTENSION_MAP = {
    ".csv":  "csv",
    ".txt":  "text",
    ".md":   "text",
    ".json": "json",
    ".pdf":  "pdf",
    ".jpg":  "image",
    ".jpeg": "image",
    ".png":  "image",
    ".webp": "image",
    ".mp4":  "video",
    ".mov":  "video",
}

ALL_TYPES = ["csv", "text", "json", "pdf", "image", "video"]


def scan(data_dir: str) -> dict:
    """
    Scan data_dir (non-recursive) and return manifest.
    Skips files starting with _ or .
    Returns empty lists for types with no matches.
    """
    manifest = {t: [] for t in ALL_TYPES}

    if not os.path.isdir(data_dir):
        return manifest

    for filename in sorted(os.listdir(data_dir)):
        if filename.startswith("_") or filename.startswith("."):
            continue

        ext = os.path.splitext(filename)[1].lower()
        data_type = EXTENSION_MAP.get(ext)

        if data_type:
            manifest[data_type].append(os.path.join(data_dir, filename))
        else:
            print(f"  [scanner] Skipped unknown file type: {filename}")

    return manifest


def has_data(manifest: dict, *types: str) -> bool:
    """Return True if manifest has at least one file for any of the given types."""
    return any(bool(manifest.get(t)) for t in types)


def read_files(file_paths: list, max_chars: int = 20000) -> str:
    """
    Read and concatenate text files. Truncates total to max_chars.
    Prepends filename header to each file's content.
    """
    parts = []
    total = 0

    for path in file_paths:
        filename = os.path.basename(path)
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
        except Exception as e:
            content = f"[Error reading file: {e}]"

        header = f"\n<data file='{filename}'>\n"
        footer = "\n</data>\n"
        chunk = header + content + footer
        if total + len(chunk) > max_chars:
            remaining = max_chars - total
            if remaining > len(header):
                parts.append(chunk[:remaining])
            break
        parts.append(chunk)
        total += len(chunk)

    return "".join(parts)
