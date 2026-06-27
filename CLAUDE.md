# LangChain 学习练习项目

> 本文件由 `/project-init` 自动生成，记录项目技术栈和开发约定。
> 每次打开这个项目时，Claude 会自动读取这个文件。

## 技术栈

| 层级 | 技术 | 一句话解释 |
|------|------|-----------|
| 语言 | Python 3.11+ | 写代码用的编程语言 |
| LLM 框架 | LangChain | 把大模型、向量库、工具串成"流水线"的框架 |
| 模型服务 | 阿里云 DashScope (通义千问 Qwen) | 提供大模型能力的云服务 |
| 向量数据库 | Chroma | 把文本变成向量存起来，方便做"相似内容"检索 |
| Web 界面 | Streamlit | 用纯 Python 就能写网页的工具 |
| API 调用 | OpenAI SDK (兼容模式) | 用 OpenAI 的调用方式访问 DashScope |

## 项目结构

```
Langchain-Chatchat/
├── langchain_mobilize.py          — 最简单的模型调用示例（入门从这里看）
├── Chat_model.py                  — 聊天模型的多轮对话示例
├── langchain_text_insert_model.py — 用 LangChain 链式调用模型
├── langchain_stream.py            — 流式输出示例
├── langchain_few_shot_prompt.py   — Few-shot 提示词模板
├── outputparser.py                — 输出解析器（链式调用）
├── JsonOutputParser.py            — JSON 格式输出解析
├── CSVLoader.py                   — 从 CSV 文件加载文档
├── InMemoryVectorStore.py         — 内存向量存储示例
├── chroma_db.py                   — Chroma 持久化向量存储
├── openai_use_base.py             — 直接用 OpenAI SDK 调用 DashScope
├── openai_stream_output.py        — OpenAI SDK 流式输出
├── apikey_use_test.py             — API Key 测试 + 思考过程展示
├── prompt_case1.py                — 信息抽取 prompt 案例
├── prompt_case2.py                — 文本相似度判断 prompt 案例
├── konw_运算符重载.py              — Python | 运算符重载原理（理解 LangChain 链式调用）
├── rag练习项目/                    — RAG 知识库应用（Streamlit + Chroma）
│   ├── app_file_uploader.py       —   Streamlit 文件上传界面
│   ├── config_data.py             —   配置文件（Chroma 路径、分块参数等）
│   └── knowledge_base.py          —   知识库核心逻辑（MD5 去重、向量化入库）
└── requirements.txt               — Python 依赖清单
```

## 依赖安装

```bash
# 1. 创建虚拟环境
python -m venv .venv

# 2. 激活虚拟环境 (Windows)
.venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt
```

## 环境变量（API Key）

项目使用阿里云 DashScope，需要设置环境变量：

```bash
# Windows PowerShell
$env:DASHSCOPE_API_KEY="你的API Key"

# Windows CMD
set DASHSCOPE_API_KEY=你的API Key

# Git Bash / Linux / macOS
export DASHSCOPE_API_KEY="你的API Key"
```

> ⚠️ **安全提醒**：API Key 只能通过环境变量设置，**绝对不要**写在代码里提交到 Git！

## 常用命令

| 做什么 | 命令 |
|--------|------|
| 安装依赖 | `pip install -r requirements.txt` |
| 运行 Streamlit 应用 | `streamlit run rag练习项目/app_file_uploader.py` |
| 运行任意示例 | `python 文件名.py`（如 `python langchain_mobilize.py`） |

## 代码规范

- 文件命名：小写 + 下划线（如 `langchain_stream.py`）
- 模型调用统一通过环境变量获取 API Key，不硬编码
- 中文注释为主，适合初学者阅读理解

## 学习路径

如果你是第一次接触 LangChain，建议按这个顺序看代码：

1. **`langchain_mobilize.py`** — 了解"调用大模型"最基本的写法
2. **`Chat_model.py`** — 理解多轮对话（system → human → ai → human）
3. **`langchain_text_insert_model.py`** — 学习 LangChain 的 `|` 管道链式调用
4. **`konw_运算符重载.py`** — 理解 `|` 为什么可以串联（Python 运算符重载原理）
5. **`langchain_few_shot_prompt.py`** — 学习 Few-shot 提示词模板
6. **`outputparser.py`** + **`JsonOutputParser.py`** — 学习输出解析器
7. **`langchain_stream.py`** — 学习流式输出
8. **`openai_use_base.py`** + **`openai_stream_output.py`** — 了解底层 OpenAI SDK 调用方式
9. **`CSVLoader.py`** → **`InMemoryVectorStore.py`** → **`chroma_db.py`** — 向量数据库三步走
10. **`rag练习项目/`** — 综合 RAG 应用实战
