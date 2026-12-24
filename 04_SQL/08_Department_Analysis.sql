-- CogniStream: Department-wise Productivity Analysis

SELECT
    d.department,
    COUNT(DISTINCT d.developer_id) AS total_developers,
    SUM(p.tasks_completed) AS total_tasks,
    ROUND(AVG(p.focus_hours), 2) AS avg_focus_hours,
    ROUND(AVG(p.working_hours), 2) AS avg_working_hours
FROM developers_clean d
JOIN productivity_clean p
    ON d.developer_id = p.developer_id
GROUP BY d.department
ORDER BY total_tasks DESC;