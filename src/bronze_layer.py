from pyspark.sql import functions as F
# Configuration set timeZone Santiago
spark.conf.set("spark.sql.session.timeZone", "America/Santiago")


raw_data = '/Volumes/00_databricks_beginner/bronze/raw_data'

df = (spark.read
      .format('csv')
      .option('header', 'true')
      .option('inferSchema', 'true')
      .load(raw_data)
      .withColumn('ingest_date', F.current_timestamp())
      )

#df.show()
display(df.limit(5))