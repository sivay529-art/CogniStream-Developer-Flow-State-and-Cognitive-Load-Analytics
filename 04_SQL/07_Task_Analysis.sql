-- CogniStream: Task Analysis

SELECT
    COUNT(*) AS total_tasks,
    ROUND(AVG(estimated_minutes), 2) AS avg_estimated_minutes,
    ROUND(AVG(actual_minutes), 2) AS avg_actual_minutes,
    MAX(actual_minutes) AS max_actual_minutes,
    MIN(actual_minutes) AS min_actual_minutes
FROM tasks_clean;