import os

TEXT = "I stayed inside because you pat every pocket except mine each morning, and I wanted one day of being found first."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 200 or "\n" in line:
        raise ValueError("entry must be one line of 1-200 characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
