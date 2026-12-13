// Problem Set 2 — Substitution
// Encrypt plaintext using a 26-letter substitution alphabet given in argv[1].
// Every letter maps to the key letter at the same position; case is preserved.

#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(int argc, string argv[])
{
    // Require exactly one key
    if (argc != 2)
    {
        printf("Usage: ./substitution key\n");
        return 1;
    }

    string key = argv[1];
    int len = strlen(key);

    // Key must be exactly 26 alphabetic characters
    if (len != 26)
    {
        printf("Key must contain 26 characters.\n");
        return 1;
    }

    // Validate: alphabetic only, no repeated letters
    bool seen[26] = { false };
    for (int i = 0; i < len; i++)
    {
        if (!isalpha((unsigned char) key[i]))
        {
            printf("Key must contain 26 characters.\n");
            return 1;
        }
        int idx = tolower((unsigned char) key[i]) - 'a';
        if (seen[idx])
        {
            printf("Key must not contain repeated characters.\n");
            return 1;
        }
        seen[idx] = true;
    }

    string plaintext = get_string("plaintext: ");
    printf("ciphertext: ");

    for (int i = 0, plen = strlen(plaintext); i < plen; i++)
    {
        char c = plaintext[i];
        if (isupper((unsigned char) c))
        {
            printf("%c", toupper((unsigned char) key[c - 'A']));
        }
        else if (islower((unsigned char) c))
        {
            printf("%c", tolower((unsigned char) key[c - 'a']));
        }
        else
        {
            printf("%c", c);
        }
    }
    printf("\n");
    return 0;
}
