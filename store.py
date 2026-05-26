"""向量存储模块。

使用 ChromaDB 持久化文档向量，并通过 OpenAI 兼容接口
调用 MiMo 的 embedding 服务完成向量化。
"""

import os
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings


def _get_embeddings() -> OpenAIEmbeddings:
    """创建统一的 embedding 实例，所有向量操作共用。"""
    return OpenAIEmbeddings(
        openai_api_key=os.getenv("MIMO_API_KEY"),
        openai_api_base=os.getenv("MIMO_API_BASE"),
    )


def create_vectorstore(documents, persist_dir: str = "./chroma_db"):
    """从文档列表构建向量库并持久化到磁盘。

    Args:
        documents: 经过切分的 Document 列表。
        persist_dir: ChromaDB 持久化目录。

    Returns:
        Chroma 向量库实例。
    """
    vectordb = Chroma.from_documents(
        documents=documents,
        embedding=_get_embeddings(),
        persist_directory=persist_dir,
    )
    vectordb.persist()
    return vectordb


def load_vectorstore(persist_dir: str = "./chroma_db"):
    """从磁盘加载已有的向量库。

    Args:
        persist_dir: ChromaDB 持久化目录。

    Returns:
        Chroma 向量库实例。
    """
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=_get_embeddings(),
    )
