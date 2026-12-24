-- CogniStream: Cognitive Load Analysis

SELECT
    ROUND(AVG(interruptions_count), 2) AS avg_interruptions,
    ROUND(AVG(coding_errors), 2) AS avg_coding_errors,
    MAX(coding_errors) AS max_coding_errors,
    MIN(coding_errors) AS min_coding_errors
FROM productivity_clean;
