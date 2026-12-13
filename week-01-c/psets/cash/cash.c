// Problem Set 1 — Cash (CS50x 2025)
// Return the minimum number of coins for a given amount of change owed,
// in cents, using the greedy algorithm with quarters, dimes, nickels, pennies.

#include <cs50.h>
#include <stdio.h>

// Coin denominations in cents
const int QUARTER = 25;
const int DIME = 10;
const int NICKEL = 5;
const int PENNY = 1;

int main(void)
{
    // Prompt until the user gives a positive number of cents
    int cents;
    do
    {
        cents = get_int("Change owed: ");
    }
    while (cents < 1);

    int coins = 0;

    // Greedy: always take the largest coin that still fits
    while (cents >= QUARTER)
    {
        cents -= QUARTER;
        coins++;
    }
    while (cents >= DIME)
    {
        cents -= DIME;
        coins++;
    }
    while (cents >= NICKEL)
    {
        cents -= NICKEL;
        coins++;
    }
    while (cents >= PENNY)
    {
        cents -= PENNY;
        coins++;
    }

    printf("%d\n", coins);
    return 0;
}
