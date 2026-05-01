import os
import json


class ParserAgent:
    def __init__(self):
        base_dir = os.path.dirname(os.path.dirname(__file__))
        rule_path = os.path.join(base_dir, "rules", "dangerous_functions.json")

        with open(rule_path, "r", encoding="utf-8") as f:
            self.rules = json.load(f)

    def detect_language(self, filename):
        if filename.endswith(".py"):
            return "python"
        if filename.endswith(".php"):
            return "php"
        if filename.endswith(".java"):
            return "java"
        return None

    def scan_file(self, filepath):
        language = self.detect_language(filepath)

        if not language:
            return []

        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        findings = []

        for func in self.rules.get(language, []):
            if func in content:
                findings.append({
                    "type": "dangerous_function",
                    "function": func,
                    "file": filepath
                })

        return findings
