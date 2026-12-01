# Retail Financial Performance & Planning

**End-to-End Financial Analytics & Decision Support | Microsoft Power BI**

## 1. Project Overview

This project demonstrates an end-to-end financial analytics solution for a retail e-commerce business, integrating transactional data with modeled financial datasets to support financial performance management, profitability analysis, cost optimization, and financial planning.

The solution transforms sales, inventory, operational expenses, and budget data into a unified management P&L, enabling business stakeholders to understand financial performance, identify profitability drivers, and evaluate the potential impact of management decisions.

## 2. Business Problem

Revenue growth alone does not necessarily translate into improved profitability. Retail businesses need visibility into how product performance, operational costs, and financial planning contribute to overall business performance.

This project addresses five key business questions:

- How is the business performing financially?
- Which products and categories contribute most to profitability?
- How efficiently is the business managing its operational costs?
- How does actual financial performance compare against budget?
- What is the potential financial impact of pricing and cost optimization initiatives?

## 3. Solution Overview

The Power BI solution consists of seven report pages:

| Report Page | Business Purpose |
|---|---|
| Home | Project introduction and report navigation |
| Financial Performance Overview | Monitor revenue, profitability, margins, and management P&L |
| Product Profitability | Identify product and category profitability drivers |
| Cost Efficiency | Evaluate operational expenses and cost efficiency |
| Financial Planning & Variance Analysis | Compare actual performance against budget and identify variance drivers |
| Profit Improvement Simulator | Evaluate financial outcomes under different business scenarios |
| Knowledge Hub | Provide data sources, business assumptions, KPI definitions, and limitations |

## 4. Key Business Insights

**Reference period: FY2023**

| Financial KPI | Result |
|---|---:|
| Net Sales | $3.83M |
| Gross Profit | $1.99M |
| Gross Margin | 51.91% |
| Operating Profit | $1.06M |
| Operating Profit Margin | 27.55% |
| Revenue vs. Budget | +89.56% |
| Operating Profit vs. Budget | +347.95% |

### Financial Performance

- Revenue significantly exceeded the modeled financial plan, contributing to stronger operating profitability.
- Operating profit margin increased from 17.71% in 2022 to 27.55% in 2023.

### Product Profitability

- Outerwear & Coats and Jeans collectively contributed approximately 23.5% of total gross profit.
- Product categories demonstrated different margin profiles, highlighting the importance of balancing revenue contribution with profitability.

### Cost Efficiency

- Operating costs as a percentage of sales decreased from 34.12% in 2022 to 24.36% in 2023.
- Fulfillment cost per order remained relatively stable despite business growth, indicating improved operating leverage at the overall business level.

### Financial Planning

- Actual operating profit exceeded budget by approximately $820K.
- Revenue growth was a major contributor to favorable profit variance, partially offset by higher variable costs.

## 5. Profit Improvement Simulator

An interactive what-if simulator enables users to evaluate the potential financial impact of three management levers:

- Selling price adjustment
- COGS reduction
- Fulfillment cost reduction

### Illustrative Scenario — FY2023

| Scenario Parameter | Adjustment |
|---|---:|
| Selling Price | +10% |
| COGS | −4% |
| Fulfillment Cost | −3% |

| Financial Outcome | Baseline | Projected |
|---|---:|---:|
| Net Sales | $3.83M | $4.22M |
| Operating Profit | $1.06M | $1.51M |
| Operating Profit Margin | 27.55% | 35.81% |

Under the selected assumptions, the scenario indicates a potential operating profit improvement of approximately **$454K (+42.99%)**.

The simulator is designed for management decision support rather than financial forecasting. Sales volume and product mix are assumed to remain constant.

## 6. Data Sources & Architecture

The project combines the public theLook E-Commerce dataset with synthetic financial datasets generated using Python.

| Data Component | Source | Granularity |
|---|---|---|
| Orders | theLook E-Commerce | Order |
| Order Items | theLook E-Commerce | Order Item |
| Inventory Items | theLook E-Commerce | Inventory Item |
| Products | theLook E-Commerce | Product |
| Fulfillment Cost | Synthetic | Order |
| Payment Fees | Synthetic | Order |
| Marketing Spend | Synthetic | Month / Channel |
| Operating Expenses | Synthetic | Month / Department / Account |
| Financial Budget | Synthetic | Month / Financial Account |

### Data Processing Workflow

Source Data → Python Financial Data Generation → Power Query Transformation → Power BI Semantic Model → DAX Business Logic → Interactive Dashboard

The semantic model integrates multiple fact tables with different levels of granularity through shared dimensions, supporting consistent financial reporting and analysis.

## 7. Financial Methodology

The project follows a management P&L structure:

- Net Sales
- Less: Cost of Goods Sold
- **Gross Profit**
- Less: Fulfillment Cost
- Less: Payment Fees
- **Contribution Profit Before Marketing**
- Less: Marketing Expenses
- **Contribution Profit After Marketing**
- Less: Operating Expenses
- **Operating Profit**

Additional analytical methodologies include:

- Year-over-year and month-over-month performance analysis
- Product and category profitability analysis
- Cost-to-revenue ratio analysis
- Actual vs. budget variance analysis
- Favorable and unfavorable variance classification
- Parameter-driven financial scenario simulation

## 8. Technical Implementation

| Technology | Application |
|---|---|
| Microsoft Power BI | Interactive reporting and visualization |
| Power Query | Data cleansing and transformation |
| DAX | Financial calculations, time intelligence, and scenario analysis |
| Python | Synthetic financial data generation |
| Pandas & NumPy | Data manipulation and financial modeling |
| Data Modeling | Multi-fact semantic model and shared dimensions |
| What-if Parameters | Interactive financial scenario simulation |
| GitHub | Version control and project documentation |

### Technical Highlights

- Multi-fact data modeling with different data granularities
- 120 DAX measure definitions organized by business function
- Dynamic management P&L calculations
- Financial variance and margin analysis
- Parameter-driven profit simulation
- Reproducible synthetic data generation with a fixed random seed
- Data validation and financial reconciliation logic
- Interactive report navigation and conditional formatting

## 9. Repository Structure

| Folder | Description |
|---|---|
| [powerbi/](./powerbi/) | Power BI report and semantic model |
| [data/](./data/) | Source and synthetic financial datasets |
| [scripts/](./scripts/) | Python generation scripts and DAX measure definitions |
| [documentation/](./documentation/) | Data model, dictionaries, and financial methodology |
| [screenshots/](./screenshots/) | Dashboard previews |
| [showcase/](./showcase/) | Full report showcase in PDF format |

## 10. Getting Started

### Explore the Report

1. Download the PBIX file from the `powerbi` folder.
2. Open the file using Microsoft Power BI Desktop.
3. Navigate through the report pages using the Home page.
4. Explore financial performance using the available filters.
5. Adjust the parameters in the Profit Improvement Simulator.

### Reproduce Synthetic Financial Data

The original Python script is available in the `scripts/python` folder.

Requirements:

- Python 3
- Pandas
- NumPy

Install the required libraries:

`pip install pandas numpy`

Place the following source CSV files in the same directory as `build_retail_costs.py`:

- orders.csv
- order_items.csv
- inventory_items.csv
- users.csv

Run the script:

`python build_retail_costs.py`

The script generates synthetic financial fact tables, business assumptions, validation summaries, and monthly reconciliation outputs.

The DAX measure definitions are available in `scripts/dax/financial_measures.dax` for technical review.

## 11. Limitations & Disclaimer

- This project is developed for educational and professional portfolio purposes.
- Financial expenses and budget data are synthetic and do not represent actual company financial results.
- The management P&L is an illustrative analytical model, not an audited financial statement prepared under IFRS or GAAP.
- Incomplete reporting periods should be considered when comparing annual performance.
- Shared operating expenses are not fully allocated to individual products.
- Scenario analysis assumes constant sales volume and product mix and excludes demand elasticity and implementation costs.
- Projected financial improvements represent modeled opportunities rather than realized business benefits.

## 12. Skills Demonstrated

**Business & Financial Analytics**

Financial Performance Management · Management P&L · Profitability Analysis · Cost Optimization · Budget Variance Analysis · Scenario Planning

**Technical Analytics**

Power BI · DAX · Power Query · Python · Data Modeling · Data Transformation · Data Visualization · Data Validation

**Business Decision Support**

Problem Framing · KPI Development · Business Insight Generation · Management Reporting · What-if Analysis

---

*An independent portfolio project demonstrating how business intelligence can bridge financial performance management and business decision-making.*

## Dashboard Preview

### Financial Performance Overview

![Financial Performance Overview](./screenshots/01-financial-performance-overview.png)

### Financial Planning & Variance Analysis

![Financial Planning](./screenshots/04-financial-planning-variance.png)

### Profit Improvement Simulator

![Profit Improvement Simulator](./screenshots/05-profit-improvement-simulator.png)

[View Full Report Showcase](./showcase/Retail_Financial_Performance.pdf)