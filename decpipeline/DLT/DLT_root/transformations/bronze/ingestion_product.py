import dlt

product_rule = {
    "rule_1" : "product_id is NOT NULL", "rule_2" : "price >= 0"
}

#ingesting products
@dlt.table(
    name = "products_stg"
)
@dlt.expect_all_or_drop(product_rule)
def products_stg():
    df = spark.readStream.table("dlt.source.products")
    return df 