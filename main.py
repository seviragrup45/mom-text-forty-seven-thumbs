import os

ENTRY = (
    "HI THIS IS MOM. THAT PHOTO WAS MY THUMB. "
    "SO ARE THE NEXT 47. THE LAST ONE IS THE CEILING."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
