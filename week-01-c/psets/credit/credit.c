// Problem Set 1 — Credit
// Validate and identify a credit card number (AMEX / MASTERCARD / VISA)
// using Luhn's algorithm, product starting digits, and length checks.

#include <cs50.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Return the number of decimal digits in n
static int num_digits(long n)
{
    if (n == 0)
    {
        return 1;
    }
    int count = 0;
    while (n > 0)
    {
        n /= 10;
        count++;
    }
    return count;
}

// Return the digit at position p (0 = rightmost / ones place)
static int digit_at(long n, int p)
{
    for (int i = 0; i < p; i++)
    {
        n /= 10;
    }
    return (int) (n % 10);
}

// Sum the digits of a number that may itself have two digits
static int sum_digits(int x)
{
    int sum = 0;
    while (x > 0)
    {
        sum += x % 10;
        x /= 10;
    }
    return sum;
}

// Luhn checksum: returns true when the card number is syntactically valid
static bool luhn_valid(long card)
{
    int total = 0;
    int length = num_digits(card);
    for (int p = 1; p < length; p += 2)
    {
        // Every other digit from the second-to-last, doubled
        total += sum_digits(2 * digit_at(card, p));
    }
    for (int p = 0; p < length; p += 2)
    {
        // Every other digit from the last, unchanged
        total += digit_at(card, p);
    }
    return total % 10 == 0;
}

int main(void)
{
    long card = get_long("Number: ");

    int length = num_digits(card);
    bool valid = luhn_valid(card);

    // Leading digits: AMEX 34/37 (15), MASTERCARD 51-55 (16), VISA 4 (13 or 16)
    int d1 = digit_at(card, length - 1);
    int d2 = digit_at(card, length - 2);

    if (valid && length == 15 && d1 == 3 && (d2 == 4 || d2 == 7))
    {
        printf("AMEX\n");
    }
    else if (valid && length == 16 && d1 == 5 && d2 >= 1 && d2 <= 5)
    {
        printf("MASTERCARD\n");
    }
    else if (valid && (length == 13 || length == 16) && d1 == 4)
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }
    return 0;
}
