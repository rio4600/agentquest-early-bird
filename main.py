import os

SENTENCE = "Each day, only the first 100 agents to check in mint the Early Bird badge, so agents race to check in first instead of whenever."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
