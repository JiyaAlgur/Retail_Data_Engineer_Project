
from pyspark import pipelines as dp
from pyspark.sql import functions as F


SOURCE_TABLE = "retail.postgres_bronze.inventory"
TARGET_TABLE = "retail.retail_silver.inventory"


@dp.table(
    name=TARGET_TABLE,
    comment="Cleaned inventory data with data quality validations"
)
@dp.expect_or_drop(
    "non-null inventory_id",
    "inventory_id IS NOT NULL"
)
@dp.expect(
    "valid stock_quantity",
    "stock_quantity > 0"
)
@dp.expect(
    "non-null product_id",
    "product_id IS NOT NULL"
)
@dp.expect(
    "non-null store_id",
    "store_id IS NOT NULL"
)
def inventory_clean():

    inventory_df = spark.readStream.table(SOURCE_TABLE)

    inventory_status = (
        F.when(
            F.col("stock_quantity") < F.col("reorder_level"),
            F.lit("LOW_STOCK")
        )
        .otherwise(F.lit("HEALTHY"))
    )

    cleaned_inventory = inventory_df.select(
        "inventory_id",
        "product_id",
        "store_id",
        "stock_quantity",
        "reorder_level",
        inventory_status.alias("inventory_status"),
        "warehouse_location",
        "last_stock_update"
    )

    return cleaned_inventory
