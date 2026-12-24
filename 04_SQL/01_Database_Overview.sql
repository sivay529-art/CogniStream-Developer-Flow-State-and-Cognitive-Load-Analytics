-- CogniStream Database Overview
-- 1. Check total records in all six tables

SELECT 'developers_clean' AS table_name, COUNT(*) AS total_records
FROM developers_clean

UNION ALL

SELECT 'work_sessions_clean', COUNT(*)
FROM work_sessions_clean

UNION ALL

SELECT 'tasks_clean', COUNT(*)
FROM tasks_clean

UNION ALL

SELECT 'interruptions_clean', COUNT(*)
FROM interruptions_clean

UNION ALL

SELECT 'coding_activity_clean', COUNT(*)
FROM coding_activity_clean

UNION ALL

SELECT 'productivity_clean', COUNT(*)
FROM productivity_clean;