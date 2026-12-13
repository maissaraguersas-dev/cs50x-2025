# Problem Set 6 — Mario (less), CS50x 2025
# Prints a right-aligned pyramid of hashes.


def main():
    # Prompt until height is an int in [1, 8]
    while True:
        try:
            height = int(input("Height: "))
        except ValueError:
            continue
        if 1 <= height <= 8:
            break

    for i in range(1, height + 1):
        print(" " * (height - i) + "#" * i)


if __name__ == "__main__":
    main()
