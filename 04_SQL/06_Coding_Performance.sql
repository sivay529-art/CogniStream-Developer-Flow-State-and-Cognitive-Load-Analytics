-- CogniStream: Coding Performance

SELECT
    SUM(lines_of_code) AS total_lines_of_code,
    ROUND(AVG(lines_of_code), 2) AS avg_lines_of_code,
    SUM(commit_count) AS total_commits,
    SUM(coding_errors) AS total_coding_errors,
    ROUND(AVG(coding_errors), 2) AS avg_coding_errors
FROM coding_activity_clean;