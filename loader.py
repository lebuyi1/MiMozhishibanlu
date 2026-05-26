"""文档加载与切分模块。

支持从本地 PDF 文件和网页 URL 加载文档，
并通过 RecursiveCharacterTextSplitter 将其切分为适合向量化的文本块。
"""

import os
from langchain.document_loaders import PyPDFLoader, WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


def load_documents(source_paths: list) -> list:
    """加载并切分多个来源的文档。

    Args:
        source_paths: 文件路径或 URL 列表。以 "http" 开头视为网页，
                      以 ".pdf" 结尾视为 PDF 文件，其余跳过。

    Returns:
        切分后的 Document 列表。
    """
    docs = []
    for path in source_paths:
        if path.startswith("http"):
            loader = WebBaseLoader(path)
        elif path.endswith(".pdf"):
            if not os.path.isfile(path):
                print(f"警告：文件不存在，已跳过 — {path}")
                continue
            loader = PyPDFLoader(path)
        else:
            print(f"警告：不支持的格式，已跳过 — {path}")
            continue
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = splitter.split_documents(docs)
    return splits
