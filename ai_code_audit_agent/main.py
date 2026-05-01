import os
from fastapi import FastAPI
from agent.parser_agent import ParserAgent
from agent.taint_agent import TaintAgent
from agent.llm_agent import LLMAgent
from agent.report_agent import ReportAgent


app = FastAPI()

parser_agent = ParserAgent()
taint_agent = TaintAgent()
llm_agent = LLMAgent()
report_agent = ReportAgent()


@app.get("/scan")
def scan_project(path: str):
    findings = []

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            parser_results = parser_agent.scan_file(filepath)
            taint_results = taint_agent.analyze(filepath)

            findings.extend(parser_results)
            findings.extend(taint_results)

            if parser_results:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    code = f.read()

                ai_result = llm_agent.analyze(code[:6000])

                findings.append({
                    "type": "llm_analysis",
                    "file": filepath,
                    "result": ai_result
                })

    report_file = report_agent.generate(findings)

    return {
        "status": "success",
        "report": report_file,
        "count": len(findings)
    }
