# Week 4 Lab — Volume

## Problem statement (summary)
CS50x 2025, Week 4 lab (`psets/4/volume/`): given `input.wav` and a scaling factor, write `output.wav` with every audio sample multiplied by the factor. The 44-byte WAV header must be copied from input to output verbatim; each 2-byte (16-bit) sample is read, scaled, and written. The provided distribution code (stubs for the header copy and the sample loop) is completed here.

## Algorithmic approach
The header is a fixed 44-byte block: one `fread` into `uint8_t header[44]`, one `fwrite`. The data section is a stream of `int16_t` samples; the program reads one sample at a time (`fread` returns the count, so `while (fread(&sample, 2, 1, input) == 1)` stops exactly at EOF), multiplies by `factor` (with a C cast back to `int16_t`), and writes it out. Truncation on overflow follows C's implementation-defined signed conversion, which on two's-complement machines wraps — acceptable per the spec since the factor tests stay in range.

## Complexity analysis
- **Time:** O(n) — every byte of the file is read and written exactly once.
- **Space:** O(1) — a 44-byte header buffer plus one 2-byte sample at a time; nothing heap-allocated (valgrind-clean).

## Exact run command
```bash
cd week-04-memory/lab/volume
make volume
./volume input.wav output.wav 2.0
```
