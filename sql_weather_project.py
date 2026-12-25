import sqlite3
import pandas as pd

conn = sqlite3.connect(":memory:")

# Sample (made-up) data
conn.executescript("""
CREATE TABLE weather (day TEXT, city TEXT, temp_c REAL, rain_mm REAL);

INSERT INTO weather VALUES
('2026-12-01','Hyderabad',28,0),
('2026-12-02','Hyderabad',27,5),
('2026-12-03','Hyderabad',25,12),
('2026-12-01','Bengaluru',24,3),
('2026-12-02','Bengaluru',23,0),
('2026-12-03','Bengaluru',22,8);
""")

queries = {
    "All data": """
        SELECT * FROM weather
    """,
    "Rainy days": """
        SELECT * FROM weather WHERE rain_mm > 0
    """,
    "Average temperature by city": """
        SELECT city, ROUND(AVG(temp_c), 1) AS avg_temp
        FROM weather
        GROUP BY city
    """,
    "Cities with total rain above 12 mm": """
        SELECT city, SUM(rain_mm) AS total_rain
        FROM weather
        GROUP BY city
        HAVING SUM(rain_mm) > 12
    """,
    "Rain label for each day": """
        SELECT *,
               CASE
                   WHEN rain_mm = 0 THEN 'Dry'
                   WHEN rain_mm <= 5 THEN 'Light'
                   ELSE 'Heavy'
               END AS rain_label
        FROM weather
    """,
    "Cities warmer than the overall average": """
        WITH city_avg AS (
            SELECT city, AVG(temp_c) AS avg_temp
            FROM weather
            GROUP BY city
        )
        SELECT city, ROUND(avg_temp, 1) AS avg_temp
        FROM city_avg
        WHERE avg_temp > (SELECT AVG(temp_c) FROM weather)
    """,
    "Hottest day in each city": """
        WITH ranked AS (
            SELECT *,
                   ROW_NUMBER() OVER (
                       PARTITION BY city ORDER BY temp_c DESC
                   ) AS rn
            FROM weather
        )
        SELECT day, city, temp_c FROM ranked WHERE rn = 1
    """,
    "Temperature change from previous day": """
        SELECT *,
               LAG(temp_c) OVER (PARTITION BY city ORDER BY day) AS yesterday,
               temp_c - LAG(temp_c) OVER (PARTITION BY city ORDER BY day) AS temp_change
        FROM weather
    """,
    "Running total of rain": """
        SELECT *,
               SUM(rain_mm) OVER (PARTITION BY city ORDER BY day) AS running_rain
        FROM weather
    """,
    "Rainfall rank in each city": """
        SELECT *,
               RANK() OVER (PARTITION BY city ORDER BY rain_mm DESC) AS rain_rank
        FROM weather
    """,
    "City summary": """
        SELECT city,
               ROUND(AVG(temp_c), 1) AS avg_temp,
               SUM(rain_mm) AS total_rain,
               SUM(CASE WHEN rain_mm > 0 THEN 1 ELSE 0 END) AS rainy_days
        FROM weather
        GROUP BY city
    """,
}

for title, query in queries.items():
    print(f"\n--- {title} ---")
    print(pd.read_sql(query, conn))

conn.close()
