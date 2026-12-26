"""Write the entry text."""
import os

TEXT = "I'll fold the chair clothes tonight, I tell myself every morning, nodding at the same hoodie that has been 'almost put away' since Tuesday and still pays no rent."
assert 1 <= len(TEXT) <= 240

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
