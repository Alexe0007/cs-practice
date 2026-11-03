def count_by_extension(paths: list[str]) -> dict:
    counts = {}
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        dot = name.rfind(".")
        if dot > 0:
            extension = name[dot + 1 :].lower()
        else:
            extension = ""
        counts[extension] = counts.get(extension, 0) + 1
    return counts


def deepest_path(paths: list[str]) -> str:
    if not paths:
        return ""
    return sorted(paths, key=lambda path: (-path.count("/"), path))[0]


UNITS = ["Б", "КБ", "МБ", "ГБ", "ТБ"]


def human_size(n_bytes: int) -> str:
    if n_bytes < 1024:
        return f"{n_bytes} Б"
    size = float(n_bytes)
    index = 0
    while size >= 1024 and index < len(UNITS) - 1:
        size /= 1024
        index += 1
    return f"{size:.1f} {UNITS[index]}"
