"""MiMo 知识伴侣 — 命令行入口。

用法：
    # 使用默认示例源
    python main.py

    # 指定自定义知识源（PDF 文件或 URL）
    python main.py ./report.pdf ./manual.pdf
    python main.py https://example.com/article ./paper.pdf

    # 跳过加载，直接进入问答（需已有向量库）
    python main.py --no-ingest
"""

import os
import sys
from dotenv import load_dotenv
from loader import load_documents
from store import create_vectorstore
from qa import build_qa_chain

load_dotenv()

DEFAULT_SOURCES = [
    "https://example.com/sample-article",
    "./sample.pdf",
]


def parse_args() -> dict:
    """解析命令行参数。

    Returns:
        dict: {
            "sources": list[str],   # 待加载的文件/URL
            "no_ingest": bool,      # 是否跳过文档加载
        }
    """
    args = sys.argv[1:]
    no_ingest = "--no-ingest" in args
    sources = [a for a in args if not a.startswith("--")]

    if not sources:
        sources = DEFAULT_SOURCES

    return {"sources": sources, "no_ingest": no_ingest}


def ingest(sources: list):
    """加载文档并构建向量库。"""
    docs = load_documents(sources)
    if not docs:
        print("未加载到任何文档，请检查源路径或 URL 是否正确。")
        sys.exit(1)
    print(f"已加载 {len(docs)} 个文本块")
    create_vectorstore(docs)
    print("向量库构建完成")


def chat():
    """进入交互式问答循环。"""
    qa = build_qa_chain()
    print("\n已就绪，输入问题开始问答（q 退出）\n")
    while True:
        query = input("你：")
        if query.strip().lower() == "q":
            break
        if not query.strip():
            continue
        result = qa({"query": query})
        print(f"MiMo：{result['result']}")

        # 如有来源文档，简要展示出处
        sources = result.get("source_documents", [])
        if sources:
            seen = set()
            print("  —— 来源：", end="")
            for doc in sources:
                src = doc.metadata.get("source", "未知")
                if src not in seen:
                    seen.add(src)
                    print(f" {src}", end="")
            print()


def main():
    config = parse_args()
    if not config["no_ingest"]:
        print(f"知识源：{config['sources']}")
        ingest(config["sources"])
    chat()


if __name__ == "__main__":
    main()
