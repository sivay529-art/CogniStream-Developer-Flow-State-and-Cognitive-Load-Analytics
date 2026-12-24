-- CogniStream: Interruption Analysis

SELECT
    COUNT(*) AS total_interruptions,
    ROUND(AVG(duration_minutes), 2) AS avg_duration,
    MAX(duration_minutes) AS max_duration,
    MIN(duration_minutes) AS min_duration
FROM interruptions_clean;