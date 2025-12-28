USE trades;
SELECT * FROM cool_trades;
SELECT COUNT(*) FROM cool_trades;
SELECT COUNT(*) FROM cool_trades
WHERE amount IS NULL;
SELECT trade_id, COUNT(*)
FROM cool_trades
GROUP BY trade_id
HAVING COUNT(*) > 1;