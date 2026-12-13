// Problem Set 1 — Mario (less comfortable)
// Print a right-aligned pyramid of hashes using the user-supplied height.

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
        // (height - i) leading spaces right-align the hashes
        for (int s = 0; s < height - i; s++)
        {
            printf(" ");
        }
        for (int j = 0; j < i; j++)
        {
            printf("#");
        }
        printf("\n");
    }
    return 0;
}
