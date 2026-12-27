
from pyspark import pipelines as dp
from pyspark.sql import functions as F


SOURCE_TABLE = "retail.postgres_bronze.product_catalog"
TARGET_TABLE = "retail.retail_silver.product_catalog"


@dp.table(
    name=TARGET_TABLE,
    comment="Standardized product catalog with CDC tracking and data quality validations"
)
@dp.expect_or_drop(
    "valid_product_id",
    "product_id IS NOT NULL AND LENGTH(TRIM(product_id)) > 0"
)
@dp.expect_or_drop(
    "valid_product_name",
    "product_name IS NOT NULL AND LENGTH(TRIM(product_name)) > 0"
)
@dp.expect("valid_category", "category IS NOT NULL")
@dp.expect("valid_price", "unit_price > 0")
@dp.expect_or_drop("valid_launch_date", "launch_date IS NOT NULL")
@dp.expect("valid_supplier", "supplier_name IS NOT NULL")
def product_catalog():

    products = spark.readStream.table(SOURCE_TABLE)

    # Apply standardization and derive product attributes
    return products.select(
        F.upper(F.trim("product_id")).alias("product_id"),
        F.initcap(F.trim("product_name")).alias("product_name"),
        F.initcap(F.trim("category")).alias("category"),

        F.coalesce(
            F.initcap(F.trim("subcategory")),
            F.lit("Unknown")
        ).alias("subcategory"),

        F.coalesce(
            F.initcap(F.trim("brand")),
            F.lit("Unknown")
        ).alias("brand"),

        F.round("unit_price", 2).alias("unit_price"),
        F.initcap(F.trim("supplier_name")).alias("supplier_name"),
        F.col("launch_date"),

        F.when(F.col("unit_price") > 50000, "PREMIUM")
         .when(F.col("unit_price") > 10000, "MID_RANGE")
         .otherwise("BUDGET")
         .alias("product_segment"),

        F.col("__START_AT").alias("start_at"),
        F.col("__END_AT").alias("end_at"),

        F.col("__END_AT").isNull().alias("is_active"),

        F.col("updated_at"),
        F.current_timestamp().alias("processed_at")
    )
