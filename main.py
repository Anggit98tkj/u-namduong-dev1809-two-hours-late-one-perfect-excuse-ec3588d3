import os

ENTRY = (
    "Boss, so sorry, just woke up on the couch fully dressed, shoes on, "
    "holding my toothbrush. Past me almost made it. There in 20."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
