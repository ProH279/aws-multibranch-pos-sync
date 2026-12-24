SELECT
    branch_id,
    COUNT(*) AS so_don,
    SUM(total_amount) AS doanh_thu_vnd
FROM "pos_analytics_db"."orders"
WHERE status = 'SYNCED'
GROUP BY branch_id
ORDER BY branch_id;
