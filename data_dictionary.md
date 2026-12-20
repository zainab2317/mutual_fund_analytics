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
11. Data Types

Dataset	Column	Data Type
benchmark_analysis	index_name	str
benchmark_analysis	starting_value	float64
benchmark_analysis	latest_value	float64
benchmark_analysis	average_daily_return	float64
benchmark_analysis	volatility	float64
benchmark_analysis	total_return_pct	float64
benchmark_analysis	annualized_volatility	float64
investor_age_analysis	age_group	str
investor_age_analysis	total_transactions	int64
investor_age_analysis	total_amount	int64
investor_state_analysis	state	str
investor_state_analysis	total_transactions	int64
investor_state_analysis	total_amount	int64
investor_transactions_cleaned	investor_id	str
investor_transactions_cleaned	transaction_date	str
investor_transactions_cleaned	amfi_code	int64
investor_transactions_cleaned	transaction_type	str
investor_transactions_cleaned	amount_inr	int64
investor_transactions_cleaned	state	str
investor_transactions_cleaned	city	str
investor_transactions_cleaned	city_tier	str
investor_transactions_cleaned	age_group	str
investor_transactions_cleaned	gender	str
investor_transactions_cleaned	annual_income_lakh	float64
investor_transactions_cleaned	payment_mode	str
investor_transactions_cleaned	kyc_status	str
monthly_transactions	month	str
monthly_transactions	total_transactions	int64
monthly_transactions	total_amount	int64
nav_history_cleaned	amfi_code	int64
nav_history_cleaned	date	str
nav_history_cleaned	nav	float64
risk_metrics	amfi_code	int64
risk_metrics	average_daily_return	float64
risk_metrics	volatility	float64
risk_metrics	annualized_volatility	float64
scheme_performance	amfi_code	int64
scheme_performance	start_date	str
scheme_performance	latest_date	str
scheme_performance	starting_nav	float64
scheme_performance	latest_nav	float64
scheme_performance	total_return_pct	float64
scheme_performance	annualized_return_pct	float64
scheme_performance_cleaned	amfi_code	int64
scheme_performance_cleaned	scheme_name	str
scheme_performance_cleaned	fund_house	str
scheme_performance_cleaned	category	str
scheme_performance_cleaned	plan	str
scheme_performance_cleaned	return_1yr_pct	float64
scheme_performance_cleaned	return_3yr_pct	float64
scheme_performance_cleaned	return_5yr_pct	float64
scheme_performance_cleaned	benchmark_3yr_pct	float64
scheme_performance_cleaned	alpha	float64
scheme_performance_cleaned	beta	float64
scheme_performance_cleaned	sharpe_ratio	float64
scheme_performance_cleaned	sortino_ratio	float64
scheme_performance_cleaned	std_dev_ann_pct	float64
scheme_performance_cleaned	max_drawdown_pct	float64
scheme_performance_cleaned	aum_crore	int64
scheme_performance_cleaned	expense_ratio_pct	float64
scheme_performance_cleaned	morningstar_rating	int64
scheme_performance_cleaned	risk_grade	str
transaction_summary	transaction_type	str
transaction_summary	total_transactions	int64
transaction_summary	total_amount	int64
transaction_summary	average_amount	float64

12. Source References

Dataset	Source
benchmark_analysis	Derived from benchmark_indices dataset
investor_age_analysis	Derived from investor transaction data
investor_state_analysis	Derived from investor transaction data
investor_transactions_cleaned	investor_transactions raw CSV
monthly_transactions	Derived from investor transaction data
nav_history_cleaned	nav_history raw CSV / MFAPI
risk_metrics	Derived from NAV history
scheme_performance	Derived from NAV history
scheme_performance_cleaned	scheme_performance raw CSV
transaction_summary	Derived from investor transaction data

13. Database Information

* Database Name: bluestock_mf.db
* Database Location: data/bluestock_mf.db
* Database Type: SQLite
* Data Loading Method: SQLAlchemy create_engine() and Pandas to_sql()
* Schema: Star Schema

Star Schema Tables

1. dim_fund
2. dim_date
3. fact_nav
4. fact_transactions
5. fact_performance
6. fact_aum