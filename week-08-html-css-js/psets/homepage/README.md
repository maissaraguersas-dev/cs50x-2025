# Problem Set 8 — Homepage

## Problem statement (summary)
CS50x 2025, Problem Set 8 (`psets/8/homepage/`): build a personal homepage of at least four interlinked pages about the student, styled with CSS, with at least one interactive feature implemented in JavaScript.

## What I built
Four linked pages — `index.html` (hero + site map), `about.html` (background and CS50 story), `projects.html` (a table of CS50x highlights), and `contact.html` (a message form with live JavaScript validation) — sharing one `styles.css` and one `script.js`. The site is responsive (flex-wrap nav, single-column layout under 560px) and uses no external frameworks.

## Algorithmic approach
The contact form's validator is a list of field descriptors `{input, hint, test, msg}`; each field gets an `input` listener that re-runs its test and paints an inline hint, and the submit handler re-validates everything before showing the success message. Regex validates the email; length thresholds validate name/message.

## Complexity analysis
- **Time:** O(1) per keystroke (three fixed tests); O(n) over fields on submit.
- **Space:** O(1).

## Exact run command
```bash
cd week-08-html-css-js/psets/homepage
python3 -m http.server 8080   # open http://localhost:8080
```
