class TaintAgent:
    def __init__(self):
        self.user_inputs = [
            "request.GET",
            "request.POST",
            "input(",
            "$_GET",
            "$_POST"
        ]

    def analyze(self, filepath):
        results = []

        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()

        for idx, line in enumerate(lines):
            for source in self.user_inputs:
                if source in line:
                    results.append({
                        "type": "taint_source",
                        "line": idx + 1,
                        "content": line.strip()
                    })

        return results
