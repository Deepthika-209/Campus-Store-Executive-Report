# Campus Store – Executive Sales Analysis Report

## 1. Executive Summary

This report presents an exploratory analysis of synthetic campus store sales data collected over a 10-day period, from 1 November 2026 to 10 November 2026.

The dataset contains 40 unique sales transactions across three product categories and two regions. Total revenue during the analysis period was **₹6,905**.

Art Supplies generated the highest category revenue, while the North region recorded higher total revenue and average order value than the South region.

## 2. Business Questions

This analysis addresses two business questions:

1. Which product category contributes the most revenue to the campus store?
2. How does sales revenue change over time, and how do order values compare between the North and South regions?

## 3. Dataset and Definitions

- **Analysis period:** 1 November 2026 – 10 November 2026.
- **Number of transactions:** 40.
- **Product categories:** Writing Supplies, Paper Products and Art Supplies.
- **Regions:** North and South.
- **Data grain:** One row represents one sales transaction.

### Key Definitions

- **Order Revenue:** Quantity × Unit Price.
- **Total Revenue:** Sum of order revenue across transactions.
- **Order Count:** Number of unique order IDs.
- **Average Order Value:** Total regional revenue divided by the number of orders.
- **Median Order Value:** Middle order revenue when individual order values are sorted.

## 4. Data Profiling and Quality Assessment

The dataset was inspected for data types, missing values, duplicate order IDs, invalid quantities, invalid prices and date coverage.

| Quality Check | Result |
|---|---:|
| Total transactions | 40 |
| Unique order IDs | 40 |
| Missing values | 0 |
| Duplicate order IDs | 0 |
| Invalid quantities | 0 |
| Invalid unit prices | 0 |
| Dates covered | 10 |
| Categories | 3 |
| Regions | 2 |

### Unusual Observation

Order CS025 recorded a quantity of 10 units at ₹20 per unit, generating ₹200 in revenue.

This is a relatively high-quantity transaction compared with some other orders. It was retained because the quantity and price are positive and there is no evidence that the transaction is incorrect.

### Data Limitation

The dataset is synthetic and created for this exercise. It may not reflect actual customer purchasing patterns or real campus store demand.

## 5. Regional Sales Summary

| Metric | North | South |
|---|---:|---:|
| Order Count | 20 | 20 |
| Total Revenue | ₹3,765 | ₹3,140 |
| Average Order Value | ₹188.25 | ₹157.00 |
| Median Order Value | ₹200 | ₹145 |

The North region generated ₹625 more revenue than the South region, even though both regions recorded the same number of orders.

The regional revenue totals reconcile with the overall revenue of ₹6,905.

## 6. Sales Visualizations

### 6.1 Category Revenue

![Category Revenue](charts/category_revenue.png)

Art Supplies generated the highest revenue of ₹3,075, followed by Paper Products at ₹2,320 and Writing Supplies at ₹1,510.

### 6.2 Daily Revenue

![Daily Revenue](charts/daily_revenue.png)

Daily revenue was highest on 6 November, at ₹870. The lowest revenue was recorded on 1 November, at ₹345.

### 6.3 Order Revenue Distribution

![Order Revenue Distribution](charts/order_revenue_distribution.png)

The histogram shows the distribution of revenue across individual sales transactions. It helps identify the range and concentration of order values.

### 6.4 Regional Order Value Comparison

![Regional Order Values](charts/regional_order_values.png)

The box plot compares individual order revenue values between the North and South regions. The regional median order values were ₹200 and ₹145, respectively.

## 7. Key Executive Findings

1. **Category performance:** Art Supplies contributed ₹3,075, approximately 44.5% of total revenue, making it the leading category.
2. **Regional performance:** North generated ₹3,765, approximately 54.5% of total revenue, while South generated ₹3,140.
3. **Order value comparison:** North's average order value was ₹188.25, compared with ₹157 in South.
4. **Daily performance:** Revenue peaked at ₹870 on 6 November and was lowest at ₹345 on 1 November.

### Possible Alternative Explanation

The higher revenue in the North region may be influenced by differences in product mix or the number of high-value purchases, rather than a difference in customer demand alone. The available dataset does not establish the reason for the observed difference.

## 8. Recommendations

1. **Review Art Supplies inventory:** Since Art Supplies generated the highest revenue, the store manager could review stock availability and monitor demand for these products.
2. **Investigate regional differences:** Compare product preferences and order patterns between North and South before making region-specific inventory decisions.
3. **Monitor daily revenue:** Continue tracking daily sales to identify recurring high-revenue and low-revenue periods using a larger dataset.

These recommendations are exploratory and should be validated using actual sales records before operational decisions are made.

## 9. Validation and Reconciliation

- Regional revenue total: ₹6,905.
- Overall revenue: ₹6,905.
- Category revenue total: ₹6,905.
- Daily revenue total: ₹6,905.
- Regional order count: 40.
- Overall unique order count: 40.

All reconciliation checks passed.

## 10. Conclusion

The analysis identified Art Supplies as the leading revenue category and North as the higher-revenue region. The visualizations provide an overview of category performance, daily sales patterns, order revenue distribution and regional order values.

The results demonstrate how Python, pandas and Matplotlib can support basic business reporting and exploratory sales analysis.