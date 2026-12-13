// Problem Set 1 — Mario (more comfortable)
// Print a double pyramid with a two-space gap, like the end of World 1-1.

#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // Prompt until the user gives a height in [1, 8]
    int height;
    do
    {
        height = get_int("Height: ");
    }
    while (height < 1 || height > 8);

    // One row per level of the pyramid
    for (int i = 1; i <= height; i++)
    {
        // Left pyramid: (height - i) spaces then i hashes
        for (int s = 0; s < height - i; s++)
        {
            printf(" ");
        }
        for (int j = 0; j < i; j++)
        {
            printf("#");
        }

        // Fixed two-space gap between the pyramids
        printf("  ");

        // Right pyramid: i hashes, no trailing spaces
        for (int j = 0; j < i; j++)
        {
            printf("#");
        }
        printf("\n");
    }
    return 0;
}
