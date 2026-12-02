# Shopify Challenge | Order Value and SQL Analysis

I built a Python analysis of **5,000 sneaker orders across 100 shops** to decide how a marketplace team should report a typical order and investigate unusually large transactions. I also wrote SQL queries for a separate fulfillment dataset.

**Main finding.** The mean order value was **$3,145.13**, while the median was **$284**. Just **63 orders accounted for 90.5%** of recorded order value. The analysis separates high quantities from unusually high implied prices so each can be checked.

[Order workbook](Shopify.xlsx) · [Reproduce the charts](analysis/verify.py) · [Reviewed SQL queries](analysis/challenge.sql) · [Original notebook](Sneakers_2021.ipynb)

## What I built

I used pandas to check order-level data, calculate mean and median order values, and investigate the shops behind the gap. In the SQL exercise, I joined the order, shipper, employee, customer, and product tables to answer three operational questions.

## What I found

### The median better describes a typical order in this sample

The workbook’s mean is **$3,145.13** and its median is **$284**. The mean summarizes total order value per order, while the median shows the midpoint of the observed orders.

![Mean and median order value](charts/order-value.svg)

### Two groups accounted for 90.5% of recorded order value

**17 bulk orders from shop 42** accounted for **76.1%** of order value. **46 orders from shop 78** accounted for another **14.4%**.

![Share of recorded order value by group](charts/revenue-concentration.svg)

### The two groups had different patterns

Shop 42’s bulk orders contained **2,000 items per order** at an implied **$352 per item**. Shop 78’s recorded order value implied **$25,725 per item**. That difference gives an analyst two specific checks: verify the bulk quantities and confirm the unusually high recorded item price.

![Implied order value per item by group](charts/implied-item-value.svg)

## How I verified it

- Recomputed the figures from the workbook, checked that order IDs were unique and amounts and quantities were positive, and calculated shares against the full order-value total. The workbook median corrects the original write-up’s $280 figure.
- Reviewed the SQL and grouped employees and products by identifier so matching names cannot merge distinct entities. The revised queries passed a synthetic SQLite check. The original SQL tables are separate from the workbook and aren't included here. The [original SQL answers](Answers.md) remain available, and their reported counts are unverified against the original tables.

```bash
python -m pip install pandas==2.2.3 openpyxl matplotlib==3.10.8
python analysis/verify.py
```

## What action it supports

Report the median when describing a typical purchase and keep the mean for reporting total value per order. Show the concentration alongside both measures, and validate the unusual quantities and prices before deciding whether they should be treated separately in reporting.

[Original challenge prompt](https://github.com/Majeedraheem/Shopify-Data-Science-Intern-Challenge/blob/0e43a379a55448543d3a913e047ccacf5649f28a/README.md)
