// Pset 4 — Filter (less) helpers, implemented by Messara Guersas.
#include "helpers.h"
#include <stdlib.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            // Round to nearest: (sum + 1) / 3 in integer math (sum <= 765)
            int avg = (image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed + 1) / 3;
            image[i][j].rgbtBlue = (BYTE) avg;
            image[i][j].rgbtGreen = (BYTE) avg;
            image[i][j].rgbtRed = (BYTE) avg;
        }
    }
    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            BYTE b = image[i][j].rgbtBlue;
            BYTE g = image[i][j].rgbtGreen;
            BYTE r = image[i][j].rgbtRed;

            // Standard sepia color matrix
            int sr = (int) (0.393 * r + 0.769 * g + 0.189 * b + 0.5);
            int sg = (int) (0.349 * r + 0.686 * g + 0.168 * b + 0.5);
            int sb = (int) (0.272 * r + 0.534 * g + 0.131 * b + 0.5);

            image[i][j].rgbtRed = (BYTE) (sr > 255 ? 255 : sr);
            image[i][j].rgbtGreen = (BYTE) (sg > 255 ? 255 : sg);
            image[i][j].rgbtBlue = (BYTE) (sb > 255 ? 255 : sb);
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        // Swap pixels across the vertical midline
        for (int j = 0; j < width / 2; j++)
        {
            RGBTRIPLE tmp = image[i][j];
            image[i][j] = image[i][width - 1 - j];
            image[i][width - 1 - j] = tmp;
        }
    }
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    // Make a copy so reads use original values while writes build the result
    RGBTRIPLE(*copy)[width] = calloc(height, width * sizeof(RGBTRIPLE));
    if (copy == NULL)
    {
        return;
    }
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            copy[i][j] = image[i][j];
        }
    }

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            // 3x3 neighborhood, clipped at image borders
            int sumB = 0, sumG = 0, sumR = 0, count = 0;
            for (int di = -1; di <= 1; di++)
            {
                for (int dj = -1; dj <= 1; dj++)
                {
                    int ni = i + di;
                    int nj = j + dj;
                    if (ni >= 0 && ni < height && nj >= 0 && nj < width)
                    {
                        sumB += copy[ni][nj].rgbtBlue;
                        sumG += copy[ni][nj].rgbtGreen;
                        sumR += copy[ni][nj].rgbtRed;
                        count++;
                    }
                }
            }
            image[i][j].rgbtBlue = (BYTE) ((sumB + count / 2) / count);
            image[i][j].rgbtGreen = (BYTE) ((sumG + count / 2) / count);
            image[i][j].rgbtRed = (BYTE) ((sumR + count / 2) / count);
        }
    }
    free(copy);
    return;
}
