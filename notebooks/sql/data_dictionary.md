# Mutual Fund Analytics - Data Dictionary

## 1. benchmark_analysis
- index_name: Name of the market benchmark.
- starting_value: Initial benchmark value.
- latest_value: Latest benchmark value.
- average_daily_return: Average daily return.
- volatility: Measure of return variation.
- total_return_pct: Total return percentage.
- annualized_volatility: Annualized risk measure.

## 2. investor_age_analysis
- age_group: Investor age category.
- total_transactions: Number of transactions.
- total_amount: Total transaction amount.

## 3. investor_state_analysis
- state: Investor state.
- total_transactions: Number of transactions.
- total_amount: Total transaction amount.

## 4. investor_transactions_cleaned
- investor_id: Unique investor identifier.
- transaction_date: Date of transaction.
- amfi_code: Mutual fund AMFI code.
- transaction_type: Type of transaction.
- amount_inr: Transaction amount in INR.
- state: Investor state.
- city: Investor city.
- city_tier: City classification.
- age_group: Investor age category.
- gender: Investor gender.
- annual_income_lakh: Annual income in lakhs.
- payment_mode: Payment method.
- kyc_status: KYC verification status.

## 5. monthly_transactions
- month: Transaction month.
- total_transactions: Monthly transaction count.
- total_amount: Monthly transaction amount.

## 6. nav_history_cleaned
- amfi_code: Mutual fund AMFI code.
- date: NAV date.
- nav: Net Asset Value.

## 7. risk_metrics
- amfi_code: Mutual fund AMFI code.
- average_daily_return: Average daily return.
- volatility: Return volatility.
- annualized_volatility: Annualized volatility.

## 8. scheme_performance
- amfi_code: Mutual fund AMFI code.
- start_date: Starting date.
- latest_date: Latest available date.
- starting_nav: Initial NAV.
- latest_nav: Latest NAV.
- total_return_pct: Total return percentage.
- annualized_return_pct: Annualized return percentage.

## 9. scheme_performance_cleaned
- amfi_code: Mutual fund AMFI code.
- scheme_name: Mutual fund scheme name.
- fund_house: Asset management company.
- category: Mutual fund category.
- plan: Investment plan.
- return_1yr_pct: One-year return percentage.
- return_3yr_pct: Three-year return percentage.
- return_5yr_pct: Five-year return percentage.
- benchmark_3yr_pct: Three-year benchmark return.
- alpha: Risk-adjusted excess return.
- beta: Market sensitivity.
- sharpe_ratio: Risk-adjusted return measure.
- sortino_ratio: Downside risk-adjusted return.
- std_dev_ann_pct: Annualized standard deviation.
- max_drawdown_pct: Maximum observed decline.
- aum_crore: Assets under management in crores.
- expense_ratio_pct: Annual expense ratio.
- morningstar_rating: Mutual fund rating.
- risk_grade: Risk classification.

## 10. transaction_summary
- transaction_type: Transaction category.
- total_transactions: Total number of transactions.
- total_amount: Total transaction amount.
- average_amount: Average transaction amount.

## Database
- Database name: mutual_fund.db
- Database type: SQLite