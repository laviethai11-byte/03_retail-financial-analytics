# Retail Financial Performance & Planning

**Financial Analytics | Performance Management | Power BI**

## 1. Project Overview.

An end-to-end retail financial analytics solution integrating e-commerce transactions with modeled financial data to support profitability analysis, cost optimization, financial planning, and management decision-making.

The solution combines a management P&L, product profitability analysis, budget variance analysis, and an interactive profit improvement simulator.

## 2. Dashboard Preview

### Financial Performance Overview

![Financial Performance Overview](./03_screenshots/02_financial_performance.png)

### Financial Planning & Variance Analysis

![Financial Planning](./03_screenshots/05_financial_planning.png)

### Profit Improvement Simulator

![Profit Improvement Simulator](./03_screenshots/06_profit_simulator.png)

**[View Full Report Showcase](./02_showcase/) | [Download Power BI Report](./01_powerbi/)**

## 3. Business Objectives

| Objective | Business Questions |
|---|---|
| Financial Performance | How is the business performing in terms of revenue, profit, and margins? |
| Product Profitability | Which product categories contribute most to profitability? |
| Cost Efficiency | How efficiently is the business managing operational costs? |
| Financial Planning | How does actual performance compare against budget? |
| Scenario Planning | What is the potential financial impact of pricing and cost optimization initiatives? |

## 4. Key Business Insights

**Reference period: FY2023 — Modeled Financial Results**

| Financial KPI | Result |
|---|---:|
| Net Sales | $3.83M |
| Gross Profit | $1.99M |
| Gross Margin | 51.91% |
| Operating Profit | $1.06M |
| Operating Profit Margin | 27.55% |

- **Profitability:** Operating profit margin improved from 17.71% in 2022 to 27.55% in 2023.
- **Product Performance:** Outerwear & Coats and Jeans contributed approximately 23.5% of total gross profit.
- **Cost Efficiency:** Operating costs as a percentage of sales decreased from 34.12% to 24.36%.
- **Financial Planning:** Operating profit exceeded the modeled budget by approximately $820K.

### Profit Improvement Simulator

An illustrative scenario combining pricing and cost optimization initiatives:

| Management Lever | Adjustment |
|---|---:|
| Selling Price | +10% |
| COGS | −4% |
| Fulfillment Cost | −3% |

| Financial Outcome | Baseline | Projected |
|---|---:|---:|
| Operating Profit | $1.06M | $1.51M |
| Operating Profit Margin | 27.55% | 35.81% |

**Potential operating profit improvement: $454K (+42.99%)**, assuming constant sales volume and product mix.

## 5. Technical Highlights

**Tools:** Microsoft Power BI · Power Query · DAX · Python · Pandas · NumPy · GitHub

- Multi-fact semantic modeling with different data granularities.
- 120 DAX measure definitions organized by business function.
- Dynamic management P&L and financial variance calculations.
- Python-based synthetic financial data generation.
- Data validation and financial reconciliation.
- Interactive what-if parameters for profit simulation.

**Data workflow:**

Source Data → Python Financial Modeling → Power Query → Semantic Model → DAX → Interactive Dashboard

![Data workflow](./06_documentation/data_workflow.png)

**Data Modelling:**

![Data Modelling](./06_documentation/Data_Modelling.png)

## 6. Project Resources

| Resource | Description |
|---|---|
| [Power BI](./01_powerbi/) | Interactive report and semantic model |
| [Showcase](./02_showcase/) | Full dashboard presentation |
| [Screenshots](./03_screenshots/) | Dashboard previews |
| [Scripts](./04_scripts/) | Python scripts and DAX measure definitions |
| [Data](./05_data/) | Source and synthetic financial datasets