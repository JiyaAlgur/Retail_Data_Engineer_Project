
CREATE OR REPLACE TABLE retail.retail_gold.calendar AS

WITH calendar_dates AS (
    SELECT EXPLODE(
        SEQUENCE(
            TO_DATE(:start_date),
            TO_DATE(:end_date),
            INTERVAL 1 DAY
        )
    ) AS date
),

calendar_attributes AS (
    SELECT
        date,
        YEAR(date) AS year,
        QUARTER(date) AS quarter,
        MONTH(date) AS month,
        DATE_FORMAT(date, 'MMMM') AS month_name,
        DATE_FORMAT(date, 'MMM') AS month_short_name,
        WEEKOFYEAR(date) AS week_of_year,
        DAYOFMONTH(date) AS day_of_month,
        DAYOFWEEK(date) AS day_of_week,
        DATE_FORMAT(date, 'EEEE') AS day_of_week_name,
        DATE_FORMAT(date, 'EEE') AS day_of_week_short_name,
        DAYOFYEAR(date) AS day_of_year,
        DAYOFWEEK(date) IN (1, 7) AS is_weekend,
        DAYOFWEEK(date) NOT IN (1, 7) AS is_weekday,
        CONCAT(YEAR(date), '-Q', QUARTER(date)) AS year_quarter,
        DATE_FORMAT(date, 'yyyy-MM') AS year_month,
        LAST_DAY(date) AS last_day_of_month,
        date = LAST_DAY(date) AS is_last_day_of_month,
        date = DATE_TRUNC('MONTH', date) AS is_first_day_of_month
    FROM calendar_dates
)

SELECT *
FROM calendar_attributes
ORDER BY date;
