import os

def count_by_extension(paths: list[str]) -> dict[str, int]:
    counts = {}
    for path in paths:
        filename = os.path.basename(path)
        if "." in filename:
            ext = filename.rsplit(".", 1)[-1].lower()
        else:
            ext = ""
        counts[ext] = counts.get(ext, 0) + 1
    return counts

def deepest_path(paths: list[str]) -> str:
    if not paths:
        return ""
    
    def depth(path):
        return path.count("/")
    
    max_depth = max(depth(path) for path in paths)
    candidates = [path for path in paths if depth(path) == max_depth]
    
    return sorted(candidates)[0]

def human_size(n_bytes: int) -> str:
    if n_bytes < 1024:
        return f"{n_bytes} Б"
    
    units = ["КБ", "МБ", "ГБ", "ТБ"]
    size = n_bytes
    unit_idx = -1
    
    while size >= 1024 and unit_idx < len(units) - 1:
        size /= 1024
        unit_idx += 1
        
    return f"{size:.1f} {units[unit_idx]}"
