import json
import os
from datetime import datetime


class ReportAgent:
    def generate(self, results):
        report = {
            "time": str(datetime.now()),
            "findings": results
        }

        os.makedirs("reports", exist_ok=True)

        filename = f"reports/report_{int(datetime.now().timestamp())}.json"

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=4, ensure_ascii=False)

        return filename
