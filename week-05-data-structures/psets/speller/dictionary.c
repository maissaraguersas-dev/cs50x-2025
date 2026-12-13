// Implements a dictionary's functionality
// Pset 5 — Speller, implemented by Messara Guersas.

#include <ctype.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// Number of buckets: 2^16 keeps chains short for ~143k words
const unsigned int N = 65536;

// Hash table
node *table[N];

// Words loaded by load() (so size() is O(1))
static unsigned int word_count = 0;

// Strtolower a word into a scratch buffer for case-insensitive compares
static void to_lower_buf(const char *word, char *buf)
{
    int i = 0;
    for (; word[i] != '\0' && i < LENGTH; i++)
    {
        buf[i] = (char) tolower((unsigned char) word[i]);
    }
    buf[i] = '\0';
}

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    char lower[LENGTH + 1];
    to_lower_buf(word, lower);

    unsigned int h = hash(lower);
    for (node *cur = table[h]; cur != NULL; cur = cur->next)
    {
        if (strcmp(cur->word, lower) == 0)
        {
            return true;
        }
    }
    return false;
}

// Hashes word to a number: djb2 (Dan Bernstein) variant, xor 33 per char
unsigned int hash(const char *word)
{
    uint64_t h = 5381;
    for (int i = 0; word[i] != '\0'; i++)
    {
        h = ((h << 5) + h) ^ (unsigned char) tolower((unsigned char) word[i]);
    }
    return (unsigned int) (h % N);
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    FILE *f = fopen(dictionary, "r");
    if (f == NULL)
    {
        return false;
    }

    char word[LENGTH + 1];
    while (fscanf(f, "%45s", word) == 1)
    {
        // Lowercase the word into the node once, at load time
        char lower[LENGTH + 1];
        to_lower_buf(word, lower);

        node *n = malloc(sizeof(node));
        if (n == NULL)
        {
            fclose(f);
            return false;
        }
        strcpy(n->word, lower);
        n->next = NULL;

        unsigned int h = hash(lower);
        n->next = table[h];
        table[h] = n;
        word_count++;
    }
    fclose(f);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    return word_count;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    for (unsigned int b = 0; b < N; b++)
    {
        node *cur = table[b];
        while (cur != NULL)
        {
            node *next = cur->next;
            free(cur);
            cur = next;
        }
        table[b] = NULL;
    }
    word_count = 0;
    return true;
}
