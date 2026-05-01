import os
from openai import OpenAI


class LLMAgent:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def analyze(self, code_snippet):
        prompt = f"""
你是一名资深代码安全审计专家。

请分析以下代码是否存在安全风险：

{code_snippet}

输出：
1. 风险类型
2. 风险原因
3. 修复建议
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content
