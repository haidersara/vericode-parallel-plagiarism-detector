
from pathlib import Path


MAX_FILE_SIZE = 5 * 1024 * 1024


def validate_files(uploaded_files):
    valid_files = []
    errors = []
    seen_names = set()

    for file in uploaded_files:
        name = file.name
        content = file.getvalue()

        if Path(name).suffix.lower() != ".cpp":
            errors.append(f"{name}: Invalid file extension.")
            continue

        if name.casefold() in seen_names:
            errors.append(f"{name}: Duplicate filename.")
            continue

        if len(content) > MAX_FILE_SIZE:
            errors.append(f"{name}: File exceeds 5 MB.")
            continue

        try:
            source = content.decode("utf-8-sig")
        except UnicodeDecodeError:
            errors.append(f"{name}: Unable to read file.")
            continue

        if not source.strip():
            errors.append(f"{name}: File is empty.")
            continue

        if "\x00" in source:
            errors.append(f"{name}: Invalid source file.")
            continue

        seen_names.add(name.casefold())

        valid_files.append({
            "submission_id": name,
            "filename": name,
            "size": len(content),
            "source": source
        })

    return valid_files, errors


def calculate_pairs(n):
    return n * (n - 1) // 2
