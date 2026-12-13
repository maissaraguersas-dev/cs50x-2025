# Problem Set 6 — Credit (Python), CS50x 2025
# Luhn-validates and identifies AMEX / MASTERCARD / VISA.


def main():
    card = get_card()
    length = len(card)

    if not luhn_valid(card):
        print("INVALID")
        return

    d1 = int(card[0])
    d2 = int(card[1])
    if length == 15 and d1 == 3 and d2 in (4, 7):
        print("AMEX")
    elif length == 16 and d1 == 5 and 1 <= d2 <= 5:
        print("MASTERCARD")
    elif length in (13, 16) and d1 == 4:
        print("VISA")
    else:
        print("INVALID")


def get_card():
    """Prompt until the user enters a non-negative integer string."""
    while True:
        try:
            card = input("Number: ")
        except EOFError:
            raise SystemExit(1)
        if card.isdigit():
            return card


def luhn_valid(card):
    total = 0
    digits = [int(c) for c in card]
    # Every other digit from the second-to-last, doubled
    for i in range(len(digits) - 2, -1, -2):
        total += sum(divmod(digits[i] * 2, 10))
    # Remaining digits
    for i in range(len(digits) - 1, -1, -2):
        total += digits[i]
    return total % 10 == 0


if __name__ == "__main__":
    main()
