-- Run against data/jobhunt.db (python -m jobhunt.export creates it).

-- 1. Response rate per role, external companies only
SELECT r.role_group,
       COUNT(*)                                        AS applications,
       SUM(f.reached_talk)                             AS talks,
       ROUND(100.0 * SUM(f.reached_talk) / COUNT(*), 1) AS rate_pct
FROM fact_application f
JOIN dim_role r ON r.role_key = f.role_key
WHERE f.channel = 'external'
GROUP BY r.role_group
ORDER BY rate_pct DESC;

-- 2. Does applying to one company several times pay off?
WITH per_company AS (
    SELECT company_id, COUNT(*) AS applications, MAX(reached_talk) AS got_talk
    FROM fact_application
    WHERE channel = 'external'
    GROUP BY company_id
)
SELECT CASE WHEN applications = 1 THEN 'one' ELSE 'several' END AS applications_sent,
       COUNT(*)                                AS companies,
       SUM(got_talk)                           AS companies_with_talk,
       ROUND(100.0 * AVG(got_talk), 1)         AS rate_pct
FROM per_company
GROUP BY applications_sent;

-- 3. First talks per month, with a running total
SELECT first_talk_month,
       COUNT(*)                                             AS first_talks,
       SUM(COUNT(*)) OVER (ORDER BY first_talk_month)       AS running_total
FROM fact_application
WHERE first_talk_month IS NOT NULL
GROUP BY first_talk_month;
