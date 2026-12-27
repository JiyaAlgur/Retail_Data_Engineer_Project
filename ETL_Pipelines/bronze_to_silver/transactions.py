
from pyspark import pipelines as dp
from pyspark.sql import functions as F


SOURCE_TABLE = "retail.blob_bronze.transactions"
TARGET_TABLE = "retail.retail_silver.transactions"


@dp.table(
    name=TARGET_TABLE,
    comment="Cleaned retail transaction data with validated sales attributes"
)
@dp.expect_or_drop(
    "non-null transaction_id",
    "transaction_id IS NOT NULL"
)
@dp.expect("valid quantity", "quantity > 0")
@dp.expect("valid selling_price", "selling_price >= 0")
@dp.expect("valid discount_amount", "discount_amount >= 0")
@dp.expect("non-null product_id", "product_id IS NOT NULL")
@dp.expect(
    "valid payment_mode",
    "payment_mode IN ('UPI','Card','Cash','Net Banking')"
)
def transactions_clean():

    transactions = spark.read.table(SOURCE_TABLE)

    # Cast numeric columns once for reuse
    quantity = F.col("quantity").cast("int")
    selling_price = F.col("selling_price").cast("int")
    discount = F.col("discount_amount").cast("int")

    # Calculate gross transaction amount
    gross_amount = quantity * selling_price

    # Parse transaction timestamp
    transaction_date = F.to_timestamp(
        F.col("transaction_timestamp"),
        "dd-MMM-yyyy hh.mm.ss a"
    )

    # Select and transform required transaction columns
    return transactions.select(
        "transaction_id",
        "opportunity_name",
        "product_id",
        "store_id",
        quantity.alias("quantity"),
        selling_price.alias("selling_price"),
        gross_amount.alias("gross_amount"),
        discount.alias("discount_amount"),
        transaction_date.alias("transaction_timestamp"),
        "payment_mode",
        "sales_channel"
    )
