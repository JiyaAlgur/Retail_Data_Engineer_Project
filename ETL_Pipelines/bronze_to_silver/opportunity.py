
from pyspark import pipelines as dp
from pyspark.sql import functions as F


SOURCE_TABLE = "retail.salesforce_bronze.opportunity"
TARGET_TABLE = "retail.retail_silver.opportunity"


@dp.table(
    name=TARGET_TABLE,
    comment="Cleaned Salesforce opportunity data with sales classifications and quality checks"
)
@dp.expect_or_drop("non-null id", "id IS NOT NULL")
@dp.expect("non-null name", "name IS NOT NULL")
@dp.expect("valid amount", "amount IS NULL OR amount >= 0")
@dp.expect(
    "valid probability",
    "probability IS NULL OR (probability >= 0 AND probability <= 100)"
)
@dp.expect(
    "valid stage",
    "stage_name IN ('Prospecting','Closed Won','Closed Lost')"
)
def opportunity_clean():

    opportunity_df = spark.readStream.table(SOURCE_TABLE)

    deal_size = (
        F.when(F.col("Amount") > 100000, "ENTERPRISE")
         .when(F.col("Amount") > 25000, "MID_MARKET")
         .otherwise("SMALL")
    )

    opportunity_columns = [
        F.col("Id").alias("id"),
        F.col("IsDeleted").alias("is_deleted"),
        F.col("AccountId").alias("account_id"),
        F.col("Name").alias("name"),
        F.col("Description").alias("description"),
        F.col("StageName").alias("stage_name"),
        F.col("Amount").alias("amount"),
        deal_size.alias("deal_size"),
        F.col("Probability").alias("probability"),
        F.col("CloseDate").alias("close_date"),
        F.col("Type").alias("type"),
        F.col("NextStep").alias("next_step"),
        F.col("LeadSource").alias("lead_source"),
        F.col("IsClosed").alias("is_closed"),
        F.col("IsWon").alias("is_won"),
        F.col("ForecastCategory").alias("forecast_category"),
        F.col("OwnerId").alias("owner_id"),
        F.col("CreatedDate").alias("created_date"),
        F.col("LastModifiedDate").alias("last_modified_date")
    ]

    return opportunity_df.select(*opportunity_columns)
