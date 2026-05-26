"""问答模块。

基于向量检索 + MiMo 大模型构建 RetrievalQA 链，
实现"检索-增强-生成"（RAG）问答。
"""

import os
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from store import load_vectorstore


def build_qa_chain():
    """构建并返回一条 RetrievalQA 问答链。

    从 ./chroma_db 加载向量库，检索最相关的 4 个文本块，
    交给 MiMo 模型生成回答。

    Returns:
        RetrievalQA 链实例，调用方式：chain({"query": "..."})
    """
    vectordb = load_vectorstore()
    llm = ChatOpenAI(
        model="mimo-34b-chat",
        openai_api_key=os.getenv("MIMO_API_KEY"),
        openai_api_base=os.getenv("MIMO_API_BASE"),
        temperature=0.1,
        max_tokens=2048,
    )
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectordb.as_retriever(search_kwargs={"k": 4}),
        return_source_documents=True,
    )
    return qa
