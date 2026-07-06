-- ============================================================
-- Hospital Patient Analytics — SQL Queries
-- Compatible with: SQLite / MySQL / PostgreSQL
-- ============================================================

-- 1. Total encounters by type
SELECT ENCOUNTERCLASS,
       COUNT(*) AS total_visits,
       ROUND(AVG(duration_mins), 1) AS avg_duration_mins
FROM encounters
GROUP BY ENCOUNTERCLASS
ORDER BY total_visits DESC;

-- 2. Peak hours (busiest)
SELECT hour,
       COUNT(*) AS patient_count
FROM encounters
GROUP BY hour
ORDER BY patient_count DESC
LIMIT 10;

-- 3. Day-of-week volume
SELECT day_of_week,
       COUNT(*) AS visits,
       ROUND(AVG(duration_mins), 1) AS avg_duration
FROM encounters
GROUP BY day_of_week
ORDER BY visits DESC;

-- 4. Long-wait bottleneck (> 60 mins)
SELECT ENCOUNTERCLASS,
       COUNT(*) AS long_wait_cases,
       ROUND(AVG(duration_mins), 1) AS avg_wait
FROM encounters
WHERE duration_mins > 60
GROUP BY ENCOUNTERCLASS
ORDER BY long_wait_cases DESC;

-- 5. Payer coverage vs claim cost
SELECT PAYER_NAME,
       COUNT(*) AS encounters,
       ROUND(AVG(TOTAL_CLAIM_COST), 2) AS avg_total_cost,
       ROUND(AVG(PAYER_COVERAGE), 2) AS avg_coverage,
       ROUND(AVG(TOTAL_CLAIM_COST - PAYER_COVERAGE), 2) AS avg_patient_cost
FROM encounters
GROUP BY PAYER_NAME
ORDER BY avg_total_cost DESC
LIMIT 10;

-- 6. Yearly trend
SELECT year,
       COUNT(*) AS total_visits,
       ROUND(AVG(duration_mins), 1) AS avg_duration
FROM encounters
GROUP BY year
ORDER BY year;

-- 7. Top 10 most common procedures
SELECT DESCRIPTION,
       COUNT(*) AS frequency,
       ROUND(AVG(BASE_COST), 2) AS avg_cost
FROM procedures
GROUP BY DESCRIPTION
ORDER BY frequency DESC
LIMIT 10;
