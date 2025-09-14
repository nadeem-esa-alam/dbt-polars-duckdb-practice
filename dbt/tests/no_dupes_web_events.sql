-- fail on duplicates
WITH dupes AS (
    SELECT customer_id,event_ts,page,event,count(*)
    FROM {{ ref('stg_web_events') }}
    GROUP by 1,2,3,4
    HAVING count(*) > 1
)
SELECT * FROM dupes
