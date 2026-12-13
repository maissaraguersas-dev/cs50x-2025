# Problem Set 7 — Movies

## Problem statement (summary)
CS50x 2025, Problem Set 7 (`psets/7/movies/`): thirteen SQL queries against `movies.db` (tables: movies, people, ratings, stars, directors), each in its own file. The questions range from simple filters (movies from 2008) to multi-hop joins (movies where both Bradley Cooper and Jennifer Lawrence starred; people who starred with the Kevin Bacon born in 1958).

## Algorithmic approach (highlights)
- Query 5 orders Harry Potter films chronologically with `LIKE 'Harry Potter%'` and `ORDER BY year`.
- Query 7 orders 2010 movies by rating DESC, then title, joining movies↔ratings and dropping unrated films via the inner join.
- Query 9 de-duplicates with `DISTINCT` and orders by birth year — people who starred in any 2004 movie.
- Query 11 ranks Chadwick Boseman's films by rating using a correlated subquery and `LIMIT 5`.
- Query 12 intersects two subqueries: movie_ids starring Bradley Cooper ∩ movie_ids starring Jennifer Lawrence.
- Query 13 finds co-stars of the 1958 Kevin Bacon via `IN (subquery)` and excludes Bacon himself.

## Complexity analysis
SQLite implements these as scans/joins over tiny tables (movies ~44k rows): each query is O(n) or O(n·m) in the worst case, returning in milliseconds. ORDER BY adds an O(k log k) sort on the filtered rows.

## Exact run command
```bash
cd week-07-sql/psets/movies
sqlite3 movies.db < 1.sql   # or: cat 1.sql | sqlite3 movies.db
```
