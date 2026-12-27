# Read CSV files from Volume using Auto Loader
source_path = "/Volumes/retail/volumes/blob_source/transactions_source/"
schema_path = "/Volumes/retail/volumes/blob_source/_schema"
checkpoint_path = "/Volumes/retail/volumes/blob_source/_checkpoint"

df = (
    spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "csv")
    .option("cloudFiles.schemaLocation", schema_path)
    .option("cloudFiles.inferColumnTypes", "true")
    .option("header", "true")
    .load(source_path)
)

# Write streaming data into the Bronze Delta table
query = (
    df.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", checkpoint_path)
    .trigger(availableNow=True)
    .toTable("retail.blob_bronze.transactions")
)

# Wait until all available files are processed
query.awaitTermination()