# AI Code Audit Agent

> Autonomous AI Security Agent for Intelligent Code Auditing

AI Code Audit Agent 是一个基于多 Agent 架构与 LLM 安全推理能力构建的智能代码审计系统，用于自动化完成代码解析、漏洞分析、污点传播推理与安全报告生成。

不同于传统规则型 SAST，本项目尝试让 AI 具备真正的「安全推理能力（Security Reasoning）」。

---

# ✨ Features

- Multi-Agent Autonomous Architecture
- AI Security Reasoning
- Dangerous Function Detection
- Taint Analysis
- LLM Vulnerability Inference
- Multi-Language Scanning
- Automatic Security Report Generation
- Extensible AST/Dataflow Analysis
- RAG-based Vulnerability Knowledge Integration
- DevSecOps Ready

---

# 🧠 Core Architecture

```text
                   ┌────────────────────┐
                   │   Target Project   │
                   └─────────┬──────────┘
                             │
                ┌────────────▼────────────┐
                │      Parser Agent       │
                │ AST / Function Parsing  │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │      Taint Agent        │
                │ User Input Propagation  │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │    Security Reasoner    │
                │      LLM Inference      │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │      Report Agent       │
                │ JSON / Risk Generation  │
                └─────────────────────────┘
```

---

# 🚀 Why This Project

传统代码审计工具存在几个问题：

- 规则引擎误报率高
- 无法理解上下文
- 缺少漏洞利用链推理
- 无法进行动态安全分析
- 很难扩展复杂业务逻辑

本项目的目标是：

> 将 AI 从“代码补全工具”升级为真正参与漏洞分析与安全决策的 Autonomous Security Agent。

---

# 🔥 Highlights

## Multi-Agent Security Workflow

系统由多个独立 Agent 协同工作：

| Agent              | Responsibility         |
| ------------------ | ---------------------- |
| Parser Agent       | 代码解析与危险函数识别 |
| Taint Agent        | 污点传播分析           |
| LLM Security Agent | 上下文漏洞推理         |
| Report Agent       | 自动生成安全报告       |

---

## AI Security Reasoning

项目不仅依赖规则匹配，而是结合：

- 上下文分析
- 调用链推理
- Sink 分析
- Payload 可利用性判断
- 历史漏洞模式

实现更接近真实安全研究员的分析逻辑。

---

# 🛠 Tech Stack

```text
Python
FastAPI
OpenAI API
Tree-sitter
Semgrep
SQLite
```

---

# 📦 Installation

## Clone

```bash
git clone https://github.com/yourname/ai-code-audit-agent.git

cd ai-code-audit-agent
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ⚙️ Configure

```bash
cp .env.example .env
```

Edit:

```env
OPENAI_API_KEY=your_api_key
```

---

# ▶️ Run

```bash
uvicorn main:app --reload
```

---

# 🔍 Scan Project

```bash
http://127.0.0.1:8000/scan?path=/target/project
```

---

# 🧩 Future Roadmap

- [ ] Full AST Taint Tracking
- [ ] Symbolic Execution
- [ ] Multi-Stage Exploit Reasoning
- [ ] Auto Payload Generation
- [ ] GitHub PR Review Bot
- [ ] AI DevSecOps Platform

---

# 📈 Vision

未来的安全工具不应该只是：

```text
规则匹配器
```

而应该是：

```text
具备推理能力的 Autonomous Security Agent
```

---

# ⚠️ Disclaimer

This project is intended for:

- authorized security research
- defensive security testing
- educational purposes only

Users are responsible for complying with all applicable laws and regulations.

---

# ⭐ Star History

If this project helps you, feel free to give it a ⭐

---

# 👨‍💻 Author

AI Security Research / Autonomous Agent / DevSecOps / Offensive Security
