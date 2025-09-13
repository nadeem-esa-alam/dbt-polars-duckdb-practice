{{ config(materialized = 'view') }}

SELECT
    CAST(EVENT_TS AS TIMESTAMP) AS event_ts,
    CAST(EVENT_DATE AS DATE)    AS event_date,
    CAST(EVENT_HOUR AS INT)     AS event_hour,
    CAST(CUSTOMER_ID AS INT)    AS customer_id,
    page,
    utm_source,
    event
FROM {{ ref('web_Events_clean') }}