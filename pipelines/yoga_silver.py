from datetime import datetime
from pyspark.sql.functions import col, concat, lit, to_date
from traqueur.spark import get_spark
from traqueur.utils import normalize_months


def run_silver(
    input_path="data/bronze/yoga_sessions", output_path="data/silver/yoga_sessions"
):
    spark = get_spark("YogaSilver")
    df = spark.read.format("delta").load(input_path)

    df = normalize_months(df, "date")
    current_year = datetime.now().year
    df = df.withColumn(
        "date", to_date(concat(col("date"), lit(f" {current_year}")), "MMM d yyyy")
    )

    df.write.format("delta").mode("overwrite").save(output_path)
    print(f"Silver table saved to {output_path}")
