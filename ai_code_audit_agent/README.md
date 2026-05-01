# AI Code Audit Agent

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置 API Key

复制：

```bash
cp .env.example .env
```

填写 OPENAI_API_KEY。

## 启动

```bash
uvicorn main:app --reload
```

## 扫描项目

```bash
http://127.0.0.1:8000/scan?path=/your/project
```
