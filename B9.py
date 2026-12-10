from pyspark.sql import functions as F

# i) Total quantity sold per city for UPI payments
upi_city_qty = (
    sales
    .filter(F.upper(F.trim(F.col("Payment"))) == "UPI")
    .groupBy(F.trim(F.col("city")).alias("city"))
    .agg(F.sum("qty").alias("total_qty"))
    .orderBy(F.desc("total_qty"))
)

upi_city_qty.show()

# ii) Replace null/blank payments with "Unknown" and add the bulk column
sales_clean = (
    sales
    .withColumn(
        "Payment",
        F.when(
            F.col("Payment").isNull() | (F.trim(F.col("Payment")) == ""),
            "Unknown"
        ).otherwise(F.col("Payment"))
    )
    .withColumn(
        "bulk",
        F.when(F.col("qty") >= 2, "yes").otherwise("no")
    )
)

bulk_yes_count = sales_clean.filter(F.col("bulk") == "yes").count()
print("Rows with bulk = 'yes':", bulk_yes_count)