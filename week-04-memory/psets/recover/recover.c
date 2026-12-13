// Problem Set 4 — Recover (CS50x 2025)
// Forensically recover the 50 JPEGs hidden in a raw camera dump.
// Implemented by Messara Guersas from the spec, from scratch.

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

int main(int argc, char *argv[])
{
    // Require exactly one argument: the forensic image
    if (argc != 2)
    {
        fprintf(stderr, "Usage: ./recover IMAGE\n");
        return 1;
    }

    FILE *card = fopen(argv[1], "r");
    if (card == NULL)
    {
        fprintf(stderr, "Could not open %s.\n", argv[1]);
        return 1;
    }

    // 512-byte blocks; the first three bytes 0xff 0xd8 0xff mark a JPEG start
    uint8_t buffer[512];
    FILE *img = NULL;
    int jpeg_count = 0;

    while (fread(buffer, 1, 512, card) == 512)
    {
        // New JPEG? (fourth byte's high nibble must be 0xe)
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff &&
            (buffer[3] & 0xf0) == 0xe0)
        {
            // Close the previous file if one is open
            if (img != NULL)
            {
                fclose(img);
            }
            // Open the next output file: 000.jpg, 001.jpg, ...
            char filename[8];
            sprintf(filename, "%03d.jpg", jpeg_count);
            img = fopen(filename, "w");
            if (img == NULL)
            {
                fclose(card);
                fprintf(stderr, "Could not create %s.\n", filename);
                return 1;
            }
            jpeg_count++;
        }

        // If a JPEG is currently open, write this block to it
        if (img != NULL)
        {
            fwrite(buffer, 1, 512, img);
        }
    }

    // Clean up
    if (img != NULL)
    {
        fclose(img);
    }
    fclose(card);
    return 0;
}
