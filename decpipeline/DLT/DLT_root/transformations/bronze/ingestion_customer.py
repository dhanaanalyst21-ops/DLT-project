import dlt

#expectations
customers_rules = {
    "rule_1" : "customer_id is NOT NULL",
    "rule_2" : "customer_name is NOT NULL"
}



@dlt.table(
    name = "customer_stg"
)

@dlt.expect_all_or_drop(customers_rules)
def customer_stg():
    df = spark.readStream.table("dlt.source.customers")
    return df


