# Week 0 — Scratch Project

## Problem statement (summary)
CS50x 2025, Problem Set 0 (`psets/0/scratch/`): build a Scratch project that uses at least two sprites, at least three scripts (blocks), and something interactive — a key press, a click, or a broadcast — and that runs for longer than a few seconds. Submitted as `project.sb3`.

## What I built ("Star Catch")
A small arcade scene with three sprites plus the Stage. The **Cat** chases the **Ball** forever: every iteration it points toward the ball, moves 4 steps, and if it touches the ball, the score variable increases by 1 and a pop sound plays. The **Ball** teleports around the stage on a 1-second glide loop, so the cat has to keep chasing. Clicking the **Star** broadcasts a "sparkle" message and resets the score to zero — the interactive reset button. A stage monitor displays the live score.

## Sprites, blocks, and logic (per sprite)
- **Stage** — owns the `score` variable (shown as a monitor) and the backdrop.
- **Cat** — `when green flag clicked` -> `set score to 0` -> `go to front` -> `forever [point towards Ball, move 4 steps, if <touching Ball?> then (change score by 1, play sound pop)]`.
- **Ball** — `when green flag clicked` -> `forever [glide 1 sec to random position]` (keeps the game alive indefinitely; the cat never quite catches it while it is mid-glide).
- **Star** — `when this sprite clicked` -> `broadcast sparkle` -> `set score to 0`.

## Complexity analysis
The game loop is O(1) per tick (a fixed number of blocks); Scratch runs ~30 frames/second, so the program sustains itself for as long as the player watches. Memory is bounded: three sprites, four costumes, one variable.

## Exact run command
Open `project.sb3` at https://scratch.mit.edu/projects/editor/ (File -> Load from your computer), then click the green flag. Click the star to reset.
