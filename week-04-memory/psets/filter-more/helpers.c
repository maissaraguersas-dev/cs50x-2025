// Pset 4 — Filter (more) helpers, implemented by Messara Guersas.
#include "helpers.h"
#include <math.h>
#include <stdlib.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int avg = (image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed + 1) / 3;
            image[i][j].rgbtBlue = (BYTE) avg;
            image[i][j].rgbtGreen = (BYTE) avg;
            image[i][j].rgbtRed = (BYTE) avg;
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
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

// Detect edges (Sobel operator)
void edges(int height, int width, RGBTRIPLE image[height][width])
{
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

    // Sobel kernels
    int gx[3][3] = {{-1, 0, 1}, {-2, 0, 2}, {-1, 0, 1}};
    int gy[3][3] = {{-1, -2, -1}, {0, 0, 0}, {1, 2, 1}};

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int gxR = 0, gxG = 0, gxB = 0;
            int gyR = 0, gyG = 0, gyB = 0;
            for (int di = -1; di <= 1; di++)
            {
                for (int dj = -1; dj <= 1; dj++)
                {
                    int ni = i + di;
                    int nj = j + dj;
                    if (ni >= 0 && ni < height && nj >= 0 && nj < width)
                    {
                        // Treat out-of-bounds pixels as black (0), per spec
                        int px = gx[di + 1][dj + 1] * copy[ni][nj].rgbtRed;
                        int py = gy[di + 1][dj + 1] * copy[ni][nj].rgbtRed;
                        gxR += px;
                        gyR += py;
                        gxG += gx[di + 1][dj + 1] * copy[ni][nj].rgbtGreen;
                        gyG += gy[di + 1][dj + 1] * copy[ni][nj].rgbtGreen;
                        gxB += gx[di + 1][dj + 1] * copy[ni][nj].rgbtBlue;
                        gyB += gy[di + 1][dj + 1] * copy[ni][nj].rgbtBlue;
                    }
                }
            }
            int mr = (int) (sqrt((double) gxR * gxR + (double) gyR * gyR) + 0.5);
            int mg = (int) (sqrt((double) gxG * gxG + (double) gyG * gyG) + 0.5);
            int mb = (int) (sqrt((double) gxB * gxB + (double) gyB * gyB) + 0.5);
            image[i][j].rgbtRed = (BYTE) (mr > 255 ? 255 : mr);
            image[i][j].rgbtGreen = (BYTE) (mg > 255 ? 255 : mg);
            image[i][j].rgbtBlue = (BYTE) (mb > 255 ? 255 : mb);
        }
    }
    free(copy);
    return;
}
