# Problem Set 6 — Mario (more), CS50x 2025
# Prints the double pyramid with a two-space gap.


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
        left = " " * (height - i) + "#" * i
        right = "#" * i
        print(left + "  " + right)


if __name__ == "__main__":
    main()
