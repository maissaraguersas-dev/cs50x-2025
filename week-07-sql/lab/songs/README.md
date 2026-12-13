# Week 7 Lab — Songs

## Problem statement (summary)
CS50x 2025, Week 7 lab (`psets/7/songs/`): write eight SQL queries (`1.sql`–`8.sql`) against `songs.db` (tables `songs`, `artists`): list all song names; names in increasing-tempo order; the five longest songs; songs with danceability, energy, and valence all above 0.75; the average energy of all songs; every song by Post Malone; the average energy of Drake's songs; and all songs featuring other artists (`feat.` in the title). Also answer a reflection question in `answers.txt`.

## Algorithmic approach
Each file holds exactly one query. Lookups by artist go through a subquery — `(SELECT id FROM artists WHERE name = 'Post Malone')` — so the answers never depend on hard-coded ids. Ordering questions use `ORDER BY` (with `DESC LIMIT 5` for the longest songs); the feature question uses `LIKE '%feat.%'`.

## Complexity analysis
All queries are single-table scans or a subquery + scan: O(n) over ~100 rows. ORDER BY adds an O(n log n) sort.

## Exact run command
```bash
cd week-07-sql/lab/songs
sqlite3 songs.db < 1.sql
```
