SELECT
    COUNT(*) AS tong_so_don,
    COUNT(DISTINCT order_id) AS so_ma_don_duy_nhat,
    SUM(total_amount) AS tong_doanh_thu_vnd
FROM "pos_analytics_db"."orders"
WHERE status = 'SYNCED';
