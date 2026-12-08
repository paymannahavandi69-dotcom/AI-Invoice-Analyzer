import logging
import warnings
from langchain_community.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma
from chromadb import PersistentClient
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever
from flashrank import Ranker
from app.config import EMBEDDING_MODEL, OLLAMA_BASE_URL

logging.getLogger("root").setLevel(logging.CRITICAL)
warnings.filterwarnings("ignore")

def build_rag():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, base_url=OLLAMA_BASE_URL)
    client = PersistentClient(path="./chroma_db")
    docs = [
        Document(page_content="FastAPI is a modern, fast web framework for building APIs with Python."),
        Document(page_content="Docker is a tool designed to make it easier to create, deploy, and run applications by using containers."),
        Document(page_content="RAG stands for Retrieval-Augmented Generation, which combines information retrieval with LLMs."),
        Document(page_content="ChromaDB is the open-source embedding database."),
    ]
    vectorstore = Chroma.from_documents(documents=docs, embedding=embeddings, client=client)
    vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 4
    hybrid_retriever = EnsembleRetriever(retrievers=[vector_retriever, bm25_retriever], weights=[0.6, 0.4])
    ranker = Ranker()
    return hybrid_retriever, ranker

def retrieve_and_rerank(hybrid_retriever, ranker, query: str, top_k: int = 3):
    docs = hybrid_retriever.invoke(query)
    passages = [{"id": i, "text": doc.page_content} for i, doc in enumerate(docs)]
    results = ranker.rerank(query, passages)
    sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
    final_docs = [docs[res["id"]] for res in sorted_results[:top_k]]
    return final_docs
