-- 1. Transaction Summary
SELECT
    transaction_type,
    total_transactions,
    total_amount,
    average_amount
FROM transaction_summary
ORDER BY total_amount DESC;


-- 2. Investor Age Group Analysis
SELECT
    age_group,
    total_transactions,
    total_amount
FROM investor_age_analysis
ORDER BY total_amount DESC;


-- 3. State-wise Transaction Analysis
SELECT
    state,
    total_transactions,
    total_amount
FROM investor_state_analysis
ORDER BY total_amount DESC
LIMIT 10;


-- 4. Monthly Transaction Trend
SELECT
    month,
    total_transactions,
    total_amount
FROM monthly_transactions
ORDER BY month;


-- 5. Latest NAV for Each Mutual Fund
SELECT
    n.amfi_code,
    n.date,
    n.nav
FROM nav_history_cleaned n
JOIN (
    SELECT
        amfi_code,
        MAX(date) AS latest_date
    FROM nav_history_cleaned
    GROUP BY amfi_code
) latest
ON n.amfi_code = latest.amfi_code
AND n.date = latest.latest_date;


-- 6. Top 10 Mutual Funds by 3-Year Returns
SELECT
    scheme_name,
    fund_house,
    category,
    return_3yr_pct
FROM scheme_performance_cleaned
ORDER BY return_3yr_pct DESC
LIMIT 10;


-- 7. Highest Risk Mutual Funds
SELECT
    amfi_code,
    average_daily_return,
    volatility,
    annualized_volatility
FROM risk_metrics
ORDER BY annualized_volatility DESC
LIMIT 10;


-- 8. Benchmark Performance Analysis
SELECT
    index_name,
    starting_value,
    latest_value,
    total_return_pct,
    annualized_volatility
FROM benchmark_analysis
ORDER BY total_return_pct DESC;


-- 9. Mutual Fund Category Performance
SELECT
    category,
    AVG(return_1yr_pct) AS average_1yr_return,
    AVG(return_3yr_pct) AS average_3yr_return,
    AVG(return_5yr_pct) AS average_5yr_return
FROM scheme_performance_cleaned
GROUP BY category
ORDER BY average_3yr_return DESC;


-- 10. Investment Amount by Mutual Fund Category
SELECT
    s.category,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount_inr) AS total_investment
FROM investor_transactions_cleaned t
JOIN scheme_performance_cleaned s
ON t.amfi_code = s.amfi_code
GROUP BY s.category
ORDER BY total_investment DESC;