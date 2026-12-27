
from pyspark import pipelines as dp
from pyspark.sql import functions as F


TRANSACTIONS_TABLE = "retail.retail_silver.transactions"
OPPORTUNITY_TABLE = "retail.retail_silver.opportunity"
TARGET_TABLE = "retail.retail_gold.fact_sales"


@dp.table(
    name=TARGET_TABLE,
    comment="Retail sales fact table enriched with Salesforce opportunity details"
)
def fact_sales():

    # Load Silver layer datasets
    transactions = spark.read.table(TRANSACTIONS_TABLE).alias("t")
    opportunities = spark.read.table(OPPORTUNITY_TABLE).alias("o")

    # Match opportunities using standardized names
    join_condition = (
        F.upper(F.trim(F.col("t.opportunity_name"))) ==
        F.upper(F.trim(F.col("o.name")))
    )

    # Enrich transaction records with opportunity details
    sales_data = transactions.join(
        opportunities,
        on=join_condition,
        how="left"
    )

    # Select fact table columns
    return sales_data.select(
        F.col("t.transaction_id"),
        F.col("t.opportunity_name"),
        F.col("t.product_id"),
        F.col("t.store_id"),
        F.col("t.quantity"),
        F.col("t.selling_price"),
        F.col("t.discount_amount"),
        F.col("t.transaction_timestamp"),
        F.to_date(F.col("t.transaction_timestamp")).alias("transaction_date"),
        F.col("t.payment_mode"),
        F.col("t.sales_channel"),
        F.col("o.name"),
        F.col("o.stage_name"),
        F.col("o.owner_id"),
        F.col("o.amount"),
        F.col("o.account_id").alias("customer_id")
    )
