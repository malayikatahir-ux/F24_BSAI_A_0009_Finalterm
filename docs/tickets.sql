SELECT t.id, t.title, c.name AS category, t.priority, u.username AS reporter
FROM tickets_ticket AS t
JOIN tickets_category AS c ON c.id = t.category_id
JOIN auth_user AS u ON u.id = t.reporter_id
WHERE t.id BETWEEN 1 AND 5 AND u.username IN ('student1','staff1')
ORDER BY t.id DESC;
