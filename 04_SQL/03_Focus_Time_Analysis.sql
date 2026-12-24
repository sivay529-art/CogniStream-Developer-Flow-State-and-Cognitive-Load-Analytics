-- CogniStream: Focus Time Analysis

SELECT
    ROUND(SUM(focus_hours), 2) AS total_focus_hours,
    ROUND(AVG(focus_hours), 2) AS avg_focus_hours,
    MAX(focus_hours) AS max_focus_hours,
    MIN(focus_hours) AS min_focus_hours
FROM productivity_clean;
