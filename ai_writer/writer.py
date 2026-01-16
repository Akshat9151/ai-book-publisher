def rewrite_chapter(input_path: str, output_path: str) -> str:
    with open(input_path, "r", encoding="utf-8") as f:
        content = f.read()

    rewritten = "Student-Friendly Version:\n\n" + content.lower()

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(rewritten)

    return rewritten  # instead of path
