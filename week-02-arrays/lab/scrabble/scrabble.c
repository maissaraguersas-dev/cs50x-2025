// Week 2 Lab — Scrabble
// Two players each type a word; score both using Scrabble letter values
// (case-insensitively, ignoring non-letters) and print the winner.

#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <string.h>

// Scrabble point values for 'a'..'z'
static const int POINTS[26] =
{
    1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10
};

// Compute the Scrabble score of a word: 0 for any non-alphabetic character
static int compute_score(const string word)
{
    int score = 0;
    for (int i = 0, len = strlen(word); i < len; i++)
    {
        if (isalpha((unsigned char) word[i]))
        {
            score += POINTS[tolower((unsigned char) word[i]) - 'a'];
        }
    }
    return score;
}

int main(void)
{
    // Player 1's word, then Player 2's word
    string word1 = get_string("Player 1: ");
    string word2 = get_string("Player 2: ");

    int score1 = compute_score(word1);
    int score2 = compute_score(word2);

    // Compare and announce
    if (score1 > score2)
    {
        printf("Player 1 wins!\n");
    }
    else if (score2 > score1)
    {
        printf("Player 2 wins!\n");
    }
    else
    {
        printf("Tie!\n");
    }
    return 0;
}
