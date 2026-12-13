// Problem Set 2 — Readability
// Score a text with the Coleman-Liau index: 0.0588*L - 0.296*S - 15.8,
// where L = letters per 100 words and S = sentences per 100 words.

#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <string.h>

static int count_letters(const string text)
{
    int letters = 0;
    for (int i = 0, len = strlen(text); i < len; i++)
    {
        if (isalpha((unsigned char) text[i]))
        {
            letters++;
        }
    }
    return letters;
}

static int count_words(const string text)
{
    // Words are space-separated tokens; any non-empty text has >= 1 word
    int words = 1;
    for (int i = 0, len = strlen(text); i < len; i++)
    {
        if (isspace((unsigned char) text[i]))
        {
            words++;
        }
    }
    return words;
}

static int count_sentences(const string text)
{
    int sentences = 0;
    for (int i = 0, len = strlen(text); i < len; i++)
    {
        char c = text[i];
        if (c == '.' || c == '!' || c == '?')
        {
            sentences++;
        }
    }
    return sentences;
}

int main(void)
{
    string text = get_string("Text: ");

    int letters = count_letters(text);
    int words = count_words(text);
    int sentences = count_sentences(text);

    // Letters and sentences per 100 words, as floats
    float L = (100.0f * letters) / words;
    float S = (100.0f * sentences) / words;

    int index = 0;
    {
        float raw = 0.0588f * L - 0.296f * S - 15.8f;
        index = (int) (raw < 0 ? raw - 0.5f : raw + 0.5f);
    }

    if (index < 1)
    {
        printf("Before Grade 1\n");
    }
    else if (index >= 16)
    {
        printf("Grade 16+\n");
    }
    else
    {
        printf("Grade %d\n", index);
    }
    return 0;
}
