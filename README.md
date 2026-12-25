# SQL Weather Analysis

## Problem
Compare temperature and rainfall between
Hyderabad and Bengaluru.

## Data
Sample (made-up) data: 2 cities, 3 days
(1–3 December 2026).

## Approach
Used SQLite with Python and pandas:
- WHERE, GROUP BY, HAVING
- CASE to label rain levels
- CTEs and a subquery
- Window functions: ROW_NUMBER, LAG,
  RANK, running SUM
- A dictionary and for loop to run all queries

## Findings
1. Hyderabad was warmer on average
   (26.7 vs 23.0 °C).
2. Hyderabad had more rain (17 vs 11 mm).
3. Both cities had 2 rainy days out of 3.

## Improvements
Next, I would use real weather data for a
longer period and add a chart.

## How to run
```bash
pip install pandas
python sql_weather_project.py
```
