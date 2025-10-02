# main.py
from pipelines.yoga_bronze import run_bronze
from pipelines.yoga_silver import run_silver
from pipelines.yoga_gold import run_gold

if __name__ == "__main__":
    run_bronze()
    run_silver()
    run_gold()
