"""Run the whole pipeline: normalize -> score -> overlap -> scenarios -> charts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.normalize import normalize, make_sources
from src.scoring import score
from src.overlap import lookthrough
from src.portfolio import scenarios, execution_plan
from src.charts import make_charts
from src.portfolio import make_report


def main():
    for name, fn in [("normalize", normalize.main), ("score", score.main),
                     ("overlap", lookthrough.main), ("scenarios", scenarios.main),
                     ("charts", make_charts.main),
                     ("sources", make_sources.main), ("execution", execution_plan.main),
                     ("report", make_report.main)]:
        print(f"\n{'='*66}\n== {name}\n{'='*66}")
        fn()
    print("\nDone. See outputs/ and research/reports/.")


if __name__ == "__main__":
    main()
