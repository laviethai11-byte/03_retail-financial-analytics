RETAIL E-COMMERCE P&L | SYNTHETIC EXPENSE MODEL

All five FACT_* CSVs are SYNTHETIC. Source sales and inventory COGS are derived from uploaded theLook CSVs.
Order statuses Complete/Shipped/Processing qualify for analytical sales per dataset author note. Returned excluded from sales and modeled only for handling expense.
Order cohort date is orders.created_at. This is a management ANALYTICAL P&L, NOT an audited accounting statement.
Monthly marketing and OpEx have no supported product-level attribution. Do not sum order-level amounts after joining order_items (double-count risk).
2019 budget uses full-year 2019 average as retrospective proxy; NOT a historical ex-ante plan. Future budgets use prior-year same-month sales.
See ASSUMPTIONS_REGISTER.csv and MONTHLY_PNL_RECONCILIATION.csv. Run build_cost_tables.py from directory with source CSVs in parent.
