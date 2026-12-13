SELECT
    Регион,
    Оборот_розница,
    Доля_розница
FROM regions
ORDER BY Оборот_розница DESC
LIMIT 10;


SELECT
    region,
    retail_share
FROM sales
ORDER BY retail_share DESC
LIMIT 10;


SELECT
    region,
    retail_share,
    food_share,
    food_share - retail_share AS difference
FROM sales
WHERE food_share > retail_share
ORDER BY difference DESC
LIMIT 10;


SELECT
    region,
    retail_turnover,
    retail_share
FROM sales
WHERE retail_turnover > 150000
  AND retail_share > 20
ORDER BY retail_share DESC;
