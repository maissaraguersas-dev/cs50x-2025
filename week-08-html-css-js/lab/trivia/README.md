# Week 8 Lab — Trivia

## Problem statement (summary)
CS50x 2025, Week 8 lab (`psets/8/trivia/`): build a trivia quiz page with at least one multiple-choice question, one free-response (text) question, and one true/false question, styled with CSS and made interactive with JavaScript that checks answers and shows feedback.

## Algorithmic approach
Each question lives in a `<section class="question">` carrying its answer in `data-answer`. `trivia.js` listens for the "Check Answers" click, walks every section, reads the chosen radio or typed text (trimmed), compares case-insensitively where appropriate, and writes per-question feedback plus a running score. Empty selections/inputs are rejected with an error message rather than silently counting wrong.

## Complexity analysis
- **Time:** O(n) over the number of questions (3 here) per check click.
- **Space:** O(1) beyond the DOM itself.

## Exact run command
```bash
cd week-08-html-css-js/lab/trivia
python3 -m http.server 8080   # open http://localhost:8080
```
