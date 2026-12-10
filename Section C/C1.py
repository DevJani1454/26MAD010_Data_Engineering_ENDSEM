from pathlib import Path
import sqlite3

import pandas as pd


WORKSPACE = Path(__file__).resolve().parent.parent
books = pd.read_excel(WORKSPACE / "Books.xlsx")
sales = pd.read_excel(WORKSPACE / "sales.xlsx")

with sqlite3.connect(":memory:") as connection:
    books.to_sql("Books", connection, index=False, if_exists="replace")
    sales.to_sql("sales", connection, index=False, if_exists="replace")

    revenue_query = """
    WITH book_sales AS (
        SELECT
            b.book_id,
            b.title,
            b.genre,
            SUM(s.qty) AS units,
            SUM(s.qty * b.Price) AS revenue
        FROM Books AS b
        JOIN sales AS s ON s.book_id = b.book_id
        GROUP BY b.book_id, b.title, b.genre
    ),
    stats AS (
        SELECT
            AVG(revenue) AS avg_revenue,
            SUM(revenue) AS total_revenue
        FROM book_sales
    )
    SELECT
        book_sales.title,
        book_sales.genre,
        book_sales.units,
        book_sales.revenue,
        ROUND(100.0 * book_sales.revenue / stats.total_revenue, 2) AS share_pct
    FROM book_sales
    CROSS JOIN stats
    WHERE book_sales.revenue > stats.avg_revenue
    ORDER BY book_sales.revenue DESC, book_sales.title;
    """

    missing_payment_query = """
    SELECT SUM(
        CASE
            WHEN Payment IS NULL OR TRIM(Payment) = '' THEN 1
            ELSE 0
        END
    ) AS missing_payment_sales
    FROM sales;
    """

    result = pd.read_sql_query(revenue_query, connection)
    stats = pd.read_sql_query(
        """
        WITH book_sales AS (
            SELECT SUM(s.qty * b.Price) AS revenue
            FROM Books AS b
            JOIN sales AS s ON s.book_id = b.book_id
            GROUP BY b.book_id
        )
        SELECT AVG(revenue) AS avg_revenue, SUM(revenue) AS total_revenue
        FROM book_sales;
        """,
        connection,
    )
    missing_payments = pd.read_sql_query(missing_payment_query, connection)

print("Books with revenue above the average:")
print(result.to_string(index=False))
print(f"\nAverage revenue per sold book: {stats.loc[0, 'avg_revenue']:.2f}")
print(f"Total revenue from sold books: {stats.loc[0, 'total_revenue']:.2f}")
print(
    "Sales with a missing payment:",
    int(missing_payments.loc[0, "missing_payment_sales"]),
)
