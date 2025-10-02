# pipelines/inspect.py
import sys
from traqueur.spark import get_spark


def inspect(layer: str, path: str):
    spark = get_spark("Inspector")

    df = spark.read.format("delta").load(path)
    print(f"\n✅ Inspecting {layer} table at {path}")
    df.printSchema()
    df.show(20, truncate=False)
    print(f"Row count: {df.count()}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: uv run python -m pipelines.inspect [raw|bronze|silver|gold]")
        sys.exit(1)

    layer = sys.argv[1].lower()

    paths = {
        "bronze": "data/bronze/yoga_sessions",
        "silver": "data/silver/yoga_sessions",
        "gold_sessions": "data/gold/yoga_summary/sessions_per_day",
        "gold_avg": "data/gold/yoga_summary/avg_duration",
    }

    if layer not in paths:
        print(f"Unknown layer: {layer}")
        print(f"Available: {list(paths.keys())}")
        sys.exit(1)

    inspect(layer, paths[layer])
