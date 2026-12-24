-- CogniStream: Work Session Analysis

SELECT
    COUNT(*) AS total_sessions,
    COUNT(DISTINCT developer_id) AS total_developers,
    ROUND(AVG(session_duration_minutes), 2) AS avg_session_minutes,
    ROUND(AVG(focus_minutes), 2) AS avg_focus_minutes,
    MAX(session_duration_minutes) AS max_session_minutes,
    MIN(session_duration_minutes) AS min_session_minutes
FROM work_sessions_clean;