"""Cat's Name entry: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = "Wi-Fi, because the whole house goes offline the moment he sits on the router."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts every character (1-280).
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
