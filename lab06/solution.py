def count_by_extension(paths: list[str]) -> dict:
    counts = {}
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if "." in name:
            extension = name.rsplit(".", 1)[1].lower()
        else:
            extension = ""
        counts[extension] = counts.get(extension, 0) + 1
    return counts


def deepest_path(paths: list[str]) -> str:
    if not paths:
        return ""
    return sorted(paths, key=lambda path: (-path.count("/"), path))[0]
