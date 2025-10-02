from traqueur.spark import get_spark
from pyspark.sql.functions import count, avg


def run_gold(
    input_path="data/silver/yoga_sessions", output_path="data/gold/yoga_summary"
):
    spark = get_spark("YogaGold")
    df = spark.read.format("delta").load(input_path)

    # sessions per day of week
    sessions_per_day = df.groupBy("day").agg(count("*").alias("session_count"))

    # avg duration per day of week
    avg_duration = df.groupBy("day").agg(
        avg("duration_mins").alias("avg_duration_mins")
    )

    sessions_per_day.write.format("delta").mode("overwrite").save(
        f"{output_path}/sessions_per_day"
    )
    avg_duration.write.format("delta").mode("overwrite").save(
        f"{output_path}/avg_duration"
    )

    print(f"Gold tables written under {output_path}")
