from traqueur.spark import get_spark
from traqueur.utils import normalize_columns, trim_strings


def run_bronze(
    input_csv="data/raw/yoga_sessions.csv", output_path="data/bronze/yoga_sessions"
):
    spark = get_spark("YogaBronze")
    df = spark.read.csv(input_csv, header=True, inferSchema=True)
    df = normalize_columns(df)
    df = trim_strings(df)
    df.write.format("delta").mode("overwrite").save(output_path)
    print(f"Bronze table saved to {output_path}")
