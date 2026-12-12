import os

TEXT = (
    "Boil spaghetti; melt white miso into foaming browned butter with "
    "a splash of pasta water and toss till it clings like silk: "
    "pure tasting-menu umami."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
