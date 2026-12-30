-- SQLite. One payment can have several authorization attempts.
CREATE TEMP VIEW journeys AS
SELECT payment_id,period,channel,amount_minor,
       max(attempt_no) AS attempts,
       max(CASE WHEN attempt_no=1 THEN outcome END) AS first_result,
       max(outcome='approved') AS paid
FROM attempts GROUP BY payment_id,period,channel,amount_minor;

CREATE TEMP VIEW metrics AS
WITH groups AS (
  SELECT period, channel, * FROM journeys
  UNION ALL SELECT period, 'All', * FROM journeys
)
SELECT period,channel,count(*) AS payments,sum(attempts) AS attempts,
       sum(paid) AS completed,
       round(100.0*sum(paid)/sum(attempts),2) AS attempt_pct,
       round(100.0*avg(paid),2) AS completion_pct,
       sum(first_result='timeout') AS timeouts,
       sum(paid AND attempts>1) AS recovered,
       sum(first_result='timeout' AND paid=0) AS unresolved_timeouts,
       sum(amount_minor*paid)/100.0 AS approved_azn
FROM groups GROUP BY period,channel;
SELECT * FROM metrics ORDER BY channel,period;
