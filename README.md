# MiMo 知识伴侣（MiMo Knowledge Mate）

基于小米 MiMo 大模型的个人知识库助手。将你的 PDF 文档、网页文章等私有知识源转化为可对话的智能问答系统。

## 功能特点

- **多源加载** — 支持本地 PDF 文件和网页 URL，自动切分为语义文本块
- **对话问答** — 基于 RAG（检索增强生成），结合向量检索与 MiMo 大模型生成精准回答
- **来源追溯** — 每次回答附带引用来源，方便核实
- **跨文档关联洞察** *(未来规划)* — 自动发现多篇文档之间的关联与矛盾，帮助你构建知识图谱

## 安装

```bash
# 克隆项目
git clone <repo-url>
cd MiMozhishibanlu

# 安装依赖
pip install -r requirements.txt
```

## 配置

1. 复制 `.env.example` 为 `.env`：

   ```bash
   cp .env.example .env
   ```

2. 在 `.env` 中填写你的 MiMo API 信息：

   ```
   MIMO_API_KEY=sk-xxxxxxxxxxxx
   MIMO_API_BASE=https://api.mimo.com/v1
   ```

## 使用

### 快速开始

将你的 PDF 文件放到项目目录下，或准备好网页地址，然后运行：

```bash
# 加载单个 PDF 并开始问答
python main.py ./my-document.pdf

# 同时加载多个来源
python main.py ./paper.pdf ./manual.pdf https://example.com/article

# 使用默认示例源（需先放置 sample.pdf）
python main.py
```

程序会先加载并索引文档，随后进入交互式问答。输入 `q` 退出。

### 跳过加载，直接问答

如果你已经构建过向量库，可以跳过文档加载步骤：

```bash
python main.py --no-ingest
```

## 获得真实 MiMo Token 后的替换说明

当前项目通过 OpenAI 兼容接口调用 MiMo 模型。获得正式 MiMo Token 后，只需修改 `.env` 文件：

1. 将 `MIMO_API_KEY` 替换为你的真实密钥。
2. 将 `MIMO_API_BASE` 替换为 MiMo 提供的实际 API 地址（格式通常为 `https://<host>/v1`）。
3. 如果 MiMo 官方提供了专用的 embedding 模型或接口，请同步更新 [store.py](store.py) 中的 embedding 配置。

无需修改业务代码，`.env` 生效后重新运行即可。

## 项目结构

```
├── main.py          # 命令行入口，参数解析与交互循环
├── loader.py        # 文档加载与文本切分
├── store.py         # 向量库创建与加载（ChromaDB）
├── qa.py            # RetrievalQA 问答链构建
├── requirements.txt # Python 依赖
├── .env.example     # 环境变量模板
└── README.md        # 项目说明
```

## License

MIT
