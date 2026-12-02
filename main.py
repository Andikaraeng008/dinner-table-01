# One line, one argument: soup is not dinner.
# Emits the entry text to the grader output directory.

import os

SENTENCE = "Soup is not a meal, it is hot water that gave up, and my uncle ate 4 bowls and still asked what was for dinner."


def emit():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, SENTENCE.encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    emit()
