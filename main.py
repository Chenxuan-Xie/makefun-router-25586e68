"""Wi-Fi router confession - one-line entry (max 280 chars)."""
import os

ENTRY = (
    "I crash at 11:47 nightly because that's when your 4K movie, smart "
    "fridge, and 47 tabs all ask a 2019 plastic box for a miracle."
)
LIMIT = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


# Entry point: write the router's confession exactly as judged.
if __name__ == "__main__":
    main()
