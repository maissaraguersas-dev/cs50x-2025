# Problem Set 4 — Filter (less)

## Problem statement (summary)
CS50x 2025 (`psets/4/filter/less/`): apply one of four filters to a 24-bit BMP: grayscale (`-g`), sepia (`-s`), reflection (`-r`), or blur (`-b`). The distribution code (filter.c, bmp.h, helpers.h, Makefile, sample images) is provided; the student implements the four functions in helpers.c.

## Algorithmic approach
- **grayscale:** each pixel becomes the average of its three channels, rounded to the nearest integer: `(B+G+R+1)/3` in integer math — identical for all channels.
- **sepia:** the standard sepia matrix (e.g. `0.393·R + 0.769·G + 0.189·B`), each channel rounded with +0.5 and clamped to 255.
- **reflect:** swap pixel (i,j) with (i, width−1−j), iterating j to width/2 — each pair moves exactly once.
- **blur:** first `calloc` a copy of the image (reads must see original values); each output pixel is the rounded average of its 3×3 neighborhood clipped at the borders (count = number of valid neighbors). The copy is freed at the end.

## Complexity analysis
- **Time:** O(H·W) per filter; blur and sepia do constant extra work per pixel (blur's neighborhood is bounded by 9). For a 400×300 image that's 120k pixels.
- **Space:** O(H·W) extra for blur (the copy); O(1) for the others. The copy is `free`d — valgrind-clean.

## Exact run command
```bash
cd week-04-memory/psets/filter-less
make filter
./filter -g images/courtyard.bmp outfile.bmp   # also -s, -r, -b
```
