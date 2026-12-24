import os

ENTRY = (
    "Microwave 2 eggs and 100g cottage cheese 90 seconds, fold in half a tin "
    "of tuna, hot sauce, lemon and crunchy cucumber: silky, spicy, salty, "
    "38g protein in 4 minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
