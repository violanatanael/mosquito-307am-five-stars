"""Mosquito at 3 a.m.: one line to /output/entry.txt."""
import os

LINE = "3:07 a.m., left ankle out from under the blanket by the fan — five stars, would bite again."

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
