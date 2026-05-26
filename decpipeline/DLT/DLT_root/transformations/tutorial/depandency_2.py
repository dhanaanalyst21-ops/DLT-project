# import dlt
# import pyspark.sql.functions
# from pyspark.sql.functions import col, lower


# #create an end to end basic pipeline
# @dlt.table(
#     name = "staging_orders"
# )
# def staging_orders():
#     df = spark.readStream.table("dlt.source.orders")
#     return df

# #transform orders
# @dlt.view(
#     name = "transformed_orders"
# )
# def transformed_orders():
#     df = spark.readStream.table("staging_orders")
#     df = df.withColumn("order_id",lower(col("order_id")))
#     return df

# #creating aggregating area

# @dlt.table(
#     name = "aggregating_orders"
# )
# def aggregating_orders():
#     df = spark.readStream.table("transformed_orders")
#     df = df.groupBy("order_id").count()
#     return df