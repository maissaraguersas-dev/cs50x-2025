// Problem Set 2 — Caesar
// Encrypt plaintext by shifting letters k positions, preserving case and
// non-alphabetical characters. Key comes from argv[1].

#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, string argv[])
{
    // Require exactly one numeric key
    if (argc != 2)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    // The key must consist only of digits; reject anything else
    for (int i = 0, len = strlen(argv[1]); i < len; i++)
    {
        if (!isdigit((unsigned char) argv[1][i]))
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }

    int key = atoi(argv[1]) % 26;

    string plaintext = get_string("plaintext: ");
    printf("ciphertext: ");

    for (int i = 0, len = strlen(plaintext); i < len; i++)
    {
        char c = plaintext[i];
        if (isupper((unsigned char) c))
        {
            printf("%c", 'A' + (c - 'A' + key) % 26);
        }
        else if (islower((unsigned char) c))
        {
            printf("%c", 'a' + (c - 'a' + key) % 26);
        }
        else
        {
            // Non-alphabetic characters pass through untouched
            printf("%c", c);
        }
    }
    printf("\n");
    return 0;
}
