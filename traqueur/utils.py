import re
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, regexp_replace, trim


def normalize_columns(df: DataFrame) -> DataFrame:
    new_cols = []
    for c in df.columns:
        c_new = c.strip().lower()
        c_new = re.sub(r"[^\w]+", "_", c_new)  # non-word → underscore
        c_new = re.sub(r"_+", "_", c_new)  # collapse multiple
        c_new = c_new.strip("_")
        new_cols.append(c_new)
    return df.toDF(*new_cols)


def normalize_months(df: DataFrame, colname: str) -> DataFrame:
    month_map = {
        "January": "Jan",
        "February": "Feb",
        "March": "Mar",
        "April": "Apr",
        "May": "May",
        "June": "Jun",
        "July": "Jul",
        "August": "Aug",
        "September": "Sep",
        "October": "Oct",
        "November": "Nov",
        "December": "Dec",
    }
    out = df
    for full, abbr in month_map.items():
        out = out.withColumn(colname, regexp_replace(col(colname), full, abbr))
    return out


def trim_strings(df: DataFrame) -> DataFrame:
    return df.select(
        [trim(col(c)).alias(c) if t == "string" else col(c) for c, t in df.dtypes]
    )
