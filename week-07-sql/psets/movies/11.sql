SELECT m.title FROM movies m
JOIN stars s ON s.movie_id = m.id
JOIN people p ON p.id = s.person_id
WHERE p.name = 'Chadwick Boseman'
ORDER BY (SELECT r.rating FROM ratings r WHERE r.movie_id = m.id) DESC
LIMIT 5;
