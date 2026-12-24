-- CogniStream: Productivity Analysis

SELECT
    COUNT(DISTINCT developer_id) AS total_developers,
    SUM(tasks_completed) AS total_tasks_completed,
    ROUND(AVG(tasks_completed), 2) AS avg_tasks_completed,
    ROUND(AVG(working_hours), 2) AS avg_working_hours,
    ROUND(AVG(focus_hours), 2) AS avg_focus_hours
FROM productivity_clean;