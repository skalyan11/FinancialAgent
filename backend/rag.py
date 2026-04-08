import os
from pathlib import Path
from typing import List
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document


class FinancialRAG:
    def __init__(self):
        self.vectorstore = None
        self.embeddings = OpenAIEmbeddings()
        self._build_index()

    def _load_docs(self) -> List[Document]:
        docs_dir = Path(__file__).parent / "financial_docs"
        documents = []
        for md_file in docs_dir.glob("*.md"):
            with open(md_file, "r") as f:
                content = f.read()
            documents.append(Document(
                page_content=content,
                metadata={"source": md_file.name}
            ))
        return documents

    def _build_index(self):
        documents = self._load_docs()
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(documents)
        self.vectorstore = FAISS.from_documents(chunks, self.embeddings)

    def retrieve(self, query: str, k: int = 4) -> str:
        results = self.vectorstore.similarity_search(query, k=k)
        return "\n\n".join([doc.page_content for doc in results])
