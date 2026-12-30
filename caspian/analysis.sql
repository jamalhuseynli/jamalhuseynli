-- SQLite. Import Orders.csv as Orders, using the header row.
CREATE TEMP VIEW violations AS
SELECT OrderID FROM Orders WHERE abs(NetSales-COGS-Expenses-Contribution)>0.005
 OR abs(NetSales-Units*Price*(1-DiscountPct/100.0)*(1-Returned))>0.005
 OR Returned NOT IN (0,1) OR date(OrderDate) IS NULL
UNION ALL SELECT OrderID FROM Orders GROUP BY OrderID HAVING count(*)<>1;

CREATE TEMP VIEW results AS
WITH segments AS (
 SELECT substr(OrderDate,1,4) AS yr,Channel AS segment,* FROM Orders
 UNION ALL SELECT substr(OrderDate,1,4),'Total',* FROM Orders
), annual AS (
 SELECT yr,segment,count(*) orders,round(sum(NetSales),2) sales,
 round(sum(Contribution),2) cm,round(100.0*sum(Contribution)/sum(NetSales),2) margin,
 round(100.0*avg(Returned),2) return_pct,round(avg(DiscountPct),2) avg_discount
 FROM segments GROUP BY yr,segment
)
SELECT *,round(cm-lag(cm) OVER(PARTITION BY segment ORDER BY yr),2) change_azn FROM annual;
SELECT * FROM results;
SELECT * FROM violations;
