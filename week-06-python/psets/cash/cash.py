# Problem Set 6 — Cash (Python), CS50x 2025
# Greedy coin change; input is a dollar amount (float).

def main():
    # Prompt until the change is a non-negative number
    while True:
        try:
            change = float(input("Change owed: "))
        except ValueError:
            continue
        if change >= 0:
            break

    cents = round(change * 100)
    coins = 0
    for coin in (25, 10, 5, 1):
        coins += cents // coin
        cents %= coin
    print(coins)


if __name__ == "__main__":
    main()
