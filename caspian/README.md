# Caspian Retail | Why did growth cost us margin?
**Jamal Huseynli · Data analytics portfolio · Fictional Azerbaijani retailer**

![Change in annual contribution](Channels.png)

Download [Caspian.html](Caspian.html) using the raw download button and open it locally in a browser. No server, account or network connection required. Switch between net sales and contribution, filter by city, category or channel, then export the matching orders for both years.

## Decision
Should the retailer expand paid social promotions? Test a smaller discount before expanding. The channel sold more but generated negative contribution in 2025.

|Metric|2024|2025|
|---|---:|---:|
|Orders|8,000|10,400|
|Net sales, AZN|1,494,807.80|1,729,137.05|
|Contribution, AZN|366,459.80|249,287.05|
|Contribution margin|24.52%|14.42%|

Paid social accounts for 97.4% of the net decline. Direct lost 9,270.05 AZN and Search gained 6,187 AZN. Paid social's mean discount rose from 3.81% to 20.03%, returns rose from 7.79% to 14.78% and acquisition cost per order increased from 14 to 24 AZN. These changes were built into the simulation. The channel split is an accounting breakdown, not evidence that a particular discount caused returns.

**Experiment.** Randomly assign eligible paid social visitors to the existing offer or a 10% discount. Hold targeting and creative constant. Compare contribution per assigned visitor after the return window closes. Track conversion and returns as guardrails. This dataset includes orders only, so it cannot estimate visitor conversion or the outcome of that test.

## Reproduce
Run python build.py using Python 3.12 in this directory to regenerate the 18,400 order rows and HTML, run the SQL checks and print channel totals. The generator uses seed 19. Run node test.cjs with Node 18+ for filter, chart, CSV and reset logic tests using DOM stubs. To inspect results in SQLite, import Orders.csv with headers as Orders and execute analysis.sql in a fresh session. The violations query should return zero rows.

## Data model
One row per order, one category and price per order. OrderID is unique. OrderDate is ISO format. City, Category and Channel are dimensions. Units × Price is gross order value. DiscountPct is in whole percentage points. Returned is 1 for a full return, 0 otherwise. NetSales is discounted revenue after returns. COGS is the product cost of retained units. Expenses includes acquisition, delivery and return handling. Contribution subtracts COGS and Expenses from NetSales. This excludes tax and fixed costs. Return rates use orders, not units. February has 28 simulated days and other months have 30, so avoid daily calendar inference.

## Power BI Desktop
The browser dashboard is complete. Orders.pq and Measures.dax are source files for a separate Power BI reconstruction. Paste Orders.pq into a blank query named Orders, edit the CSV path and apply. Add the measures individually. Filter Year to 2025 and compare Net Sales and Sales PY by Month. No PBIX included.
