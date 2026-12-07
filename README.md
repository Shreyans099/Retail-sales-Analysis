# Retail-sales-Analysis
## 1. Background and Overview

### Project Background

This project focuses on analyzing retail sales data to understand business performance, identify profitable product categories, and examine factors affecting profitability.

The analysis uses Python to explore sales, profit, quantity, discounts, customer segments, shipping methods, and geographical performance.

### Project Objectives

- Understand the structure and quality of the retail sales dataset.
- Analyze sales and profit across different product categories.
- Investigate the relationship between discounts and profitability.
- Compare business performance across regions, states, and cities.
- Evaluate sales and profit across customer segments and shipping methods.
- Identify profitable areas and loss-making segments.
- Develop business recommendations based on the findings.

### Tools and Technologies

- Python
- Pandas
- Matplotlib
- Visual Studio Code
- Thonny

---

## 2. Data Structure Overview

### Dataset Description

The dataset contains retail transaction records with information about products, customers, geographical locations, shipping methods, sales, discounts, and profits.

After removing duplicate records, the dataset contains **9,977 rows and 13 columns**.

### Column Descriptions

| Column | Description |
|---|---|
| Ship Mode | Shipping method used for an order |
| Segment | Customer segment |
| Country | Country where the transaction occurred |
| City | City associated with the transaction |
| State | State associated with the transaction |
| Postal Code | Postal code of the location |
| Region | Geographical region |
| Category | Main product category |
| Sub-Category | Product subcategory |
| Sales | Revenue generated |
| Quantity | Number of products sold |
| Discount | Discount applied |
| Profit | Profit generated from the transaction |

### Data Cleaning and Preparation

The following data preparation steps were performed:

- Inspected the first few rows of the dataset.
- Checked dataset dimensions and column names.
- Examined data types and missing values.
- Identified duplicate records.
- Removed duplicate rows using Pandas.
- Verified the dataset after duplicate removal.
- Generated descriptive statistics using `describe()`.

---

## 3. Executive Summary

The analysis explored retail sales and profitability across products, customer segments, shipping methods, and geographical locations.

### Key Findings

- Consumer customers generated the highest sales and profit among the three customer segments.
- Standard Class shipping recorded the highest total sales and profit among shipping methods.
- Technology and Office Supplies generated positive profits across all four regions.
- Furniture in the Central region generated a loss of approximately **$2,906.15**.
- California recorded the highest state-level profit at approximately **$76,330.79**.
- Texas recorded the largest state-level loss at approximately **$25,750.98**.
- New York City was the most profitable city, generating approximately **$62,013.90** in profit.
- Philadelphia recorded the largest city-level loss at approximately **$13,843.21**.

Overall, the analysis highlights that high sales do not always translate into high profitability.

---

## 4. Insights Deep Dive

### 4.1 Category-wise Sales and Profit Analysis

- Calculated total sales for each product category.
- Visualized category-wise sales using a bar chart.
- Calculated total profit by category.
- Created a category summary containing total sales, total profit, and profit margin.

### 4.2 Furniture Discount and Profitability Analysis

Focused on the Furniture category to investigate its profitability and discount patterns.

Analysis performed:

- Calculated total profit for each Furniture subcategory.
- Examined average discounts, total sales, and total profit by Furniture subcategory.
- Created a scatter plot to visualize the relationship between discounts and profit.
- Calculated discount-profit correlation for Furniture.

### 4.3 Discount and Profit Correlation

Investigated the relationship between discounts and profit at different levels:

- Overall discount-profit correlation.
- Furniture discount-profit correlation.
- Category-wise discount-profit correlation.

A bar chart was created to compare the correlation across product categories.

### 4.4 Regional Sales and Profitability Analysis

- Calculated total sales, profit, and quantity by region.
- Calculated regional profit margins.
- Created a pivot table comparing profit across regions and product categories.
- Visualized regional and category-wise profitability using a grouped bar chart.
- Identified loss-making region-category combinations.

**Key finding:** Furniture in the Central region generated a loss of approximately $2,906.15, while Technology and Office Supplies remained profitable across all four regions.

### 4.5 Customer Segment Analysis

Compared Consumer, Corporate, and Home Office segments using total sales, profit, and quantity.

| Segment | Sales | Profit | Quantity |
|---|---:|---:|---:|
| Consumer | 1,160,833 | 134,007 | 19,497 |
| Corporate | 706,070 | 91,955 | 11,591 |
| Home Office | 429,293 | 60,279 | 6,732 |

**Key finding:** Consumer generated the highest sales, profit, and quantity among all three segments.

A grouped bar chart was created to compare sales and profit.

### 4.6 Shipping Mode Analysis

Compared sales, profit, and quantity across different shipping methods.

| Ship Mode | Sales | Profit | Quantity |
|---|---:|---:|---:|
| First Class | 351,380 | 48,954 | 5,690 |
| Same Day | 128,322 | 15,872 | 1,956 |
| Second Class | 459,177 | 57,447 | 7,418 |
| Standard Class | 1,357,316 | 163,969 | 22,756 |

**Key finding:** Standard Class recorded the highest total sales, profit, and quantity, while Same Day recorded the lowest.

A bar chart was created to compare sales and profit across shipping methods.

### 4.7 State-wise Sales and Profit Analysis

- Grouped transactions by state.
- Calculated total sales and profit.
- Identified the top 10 and bottom 10 states based on profit.
- Created separate horizontal bar charts for the most and least profitable states.

**Key findings:**

- California generated the highest profit at approximately $76,330.79.
- New York followed with approximately $74,015.46.
- Texas recorded the largest loss at approximately $25,750.98.
- Ohio and Pennsylvania also recorded substantial losses.

### 4.8 City-wise Sales and Profit Analysis

- Grouped transactions by city.
- Calculated total sales and profit.
- Identified the 10 most and least profitable cities.
- Created horizontal bar charts to visualize city-level profitability.

**Key findings:**

- New York City generated the highest profit at approximately $62,013.90.
- Los Angeles and Seattle ranked second and third.
- Philadelphia recorded the largest loss at approximately $13,843.21.
- Houston also recorded a substantial loss of approximately $10,175.18.

---

## 5. Recommendations

Based on the findings from the analysis, the following business recommendations can be considered:

### 5.1 Review Discount Strategies

Investigate discount practices, particularly in Furniture, to understand how discount levels relate to profitability. Evaluate whether certain discounts are reducing profit margins.

### 5.2 Improve Furniture Profitability

Pay closer attention to Furniture performance in the Central region, where the category recorded a loss. Investigate the underlying product and discount patterns before making pricing decisions.

### 5.3 Investigate Loss-making States

Review business performance in Texas, Ohio, and Pennsylvania. Examine product mix, discounting, and other available transaction level factors to identify potential reasons for losses.

### 5.4 Investigate Loss-making Cities

Give additional attention to Philadelphia and Houston, which recorded substantial losses despite generating considerable sales.

### 5.5 Maintain Strong Customer Segments

Consumer customers contribute the largest share of sales and profit. Continue monitoring this segment while identifying opportunities to improve Corporate and Home Office performance.

### 5.6 Evaluate Shipping Performance

Standard Class generates the highest total profit and sales. However, further order-level analysis would be required to compare shipping methods fairly on a per-order basis.

### Conclusion

This project demonstrates how Python, Pandas, and Matplotlib can be used to explore retail data, identify profitability patterns, and generate actionable business insights.

The analysis provides a foundation for better understanding product performance, customer segments, shipping methods, and geographical profitability.
