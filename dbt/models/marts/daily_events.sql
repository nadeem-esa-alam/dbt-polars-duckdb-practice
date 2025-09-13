{{ config(materialized='table') }}

SELECT
    event_date AS date,
    count(*) AS events,
    COUNT(CASE WHEN event = 'checkout' THEN 1 END) AS checkouts
FROM {{ ref('stg_web_events') }}
GROUP BY 1
ORDER BY 1