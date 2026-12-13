# Problem Set 4 — Filter (more)

## Problem statement (summary)
CS50x 2025 (`psets/4/filter/more/`): implement grayscale (`-g`), reflection (`-r`), blur (`-b`), and edge detection (`-e`, the Sobel operator) for 24-bit BMPs. Same distribution structure as filter-less; helpers.c implements the four functions.

## Algorithmic approach
grayscale/reflect/blur are as in filter-less. **edges** runs the Sobel operator: Gx and Gy kernels `{{-1,0,1},{-2,0,2},{-1,0,1}}` and `{{-1,-2,-1},{0,0,0},{1,2,1}}` are convolved with each channel over a 3×3 neighborhood (out-of-bounds pixels treated as black, per spec); each channel becomes `round(√(gx² + gy²))`, clamped to 255. Like blur, edges works on a `calloc`'d copy so kernel reads use original pixels, freed afterwards.

## Complexity analysis
- **Time:** O(H·W) — 9 neighbor reads per pixel per channel for blur/edges; ≤ 27 operations per pixel total.
- **Space:** O(H·W) for the working copy in blur and edges (freed — valgrind-clean); O(1) for grayscale/reflect.

## Exact run command
```bash
cd week-04-memory/psets/filter-more
make filter
./filter -e images/courtyard.bmp outfile.bmp   # also -g, -r, -b
```
