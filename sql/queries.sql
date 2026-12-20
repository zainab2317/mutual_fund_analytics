-- 1. Top 5 Funds by AUM
SELECT
    d.scheme_name,
    a.aum_crore
FROM fact_aum a
JOIN dim_fund d ON a.fund_key = d.fund_key
ORDER BY a.aum_crore DESC
LIMIT 5;

-- 2. Average NAV per Month
SELECT
    d.year,
    d.month,
    AVG(n.nav) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

-- 3. SIP Year-over-Year Growth
WITH yearly_sip AS (
    SELECT
        d.year,
        SUM(t.amount_inr) AS sip_amount
    FROM fact_transactions t
    JOIN dim_date d ON t.date_key = d.date_key
    WHERE LOWER(t.transaction_type) = 'sip'
    GROUP BY d.year
)
SELECT
    year,
    sip_amount,
    LAG(sip_amount) OVER (ORDER BY year) AS previous_year_sip,
    ROUND(
        (sip_amount - LAG(sip_amount) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(sip_amount) OVER (ORDER BY year), 0), 2
    ) AS yoy_growth_pct
FROM yearly_sip;

-- 4. Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- 5. Funds with Expense Ratio Below 1%
SELECT
    scheme_name,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

-- 6. Top 10 Funds by 3-Year Returns
SELECT
    d.scheme_name,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund d ON p.fund_key = d.fund_key
ORDER BY p.return_3yr_pct DESC
LIMIT 10;

-- 7. Average 1-Year Returns by Category
SELECT
    d.category,
    AVG(p.return_1yr_pct) AS average_1yr_return
FROM fact_performance p
JOIN dim_fund d ON p.fund_key = d.fund_key
GROUP BY d.category;

-- 8. Highest Risk Funds
SELECT
    d.scheme_name,
    p.std_dev_ann_pct,
    p.beta
FROM fact_performance p
JOIN dim_fund d ON p.fund_key = d.fund_key
ORDER BY p.std_dev_ann_pct DESC
LIMIT 10;

-- 9. Transaction Summary by Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount,
    AVG(amount_inr) AS average_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 10. Average NAV by Fund
SELECT
    d.scheme_name,
    AVG(n.nav) AS average_nav
FROM fact_nav n
JOIN dim_fund d ON n.fund_key = d.fund_key
GROUP BY d.scheme_name
ORDER BY average_nav DESC;