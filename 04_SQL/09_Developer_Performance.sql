-- CogniStream: Developer-wise Productivity

SELECT
    developer_id,
    SUM(tasks_completed) AS total_tasks,
    ROUND(AVG(focus_hours), 2) AS avg_focus_hours,
    ROUND(AVG(working_hours), 2) AS avg_working_hours,
    ROUND(AVG(coding_errors), 2) AS avg_coding_errors
FROM productivity_clean
GROUP BY developer_id
ORDER BY total_tasks DESC;