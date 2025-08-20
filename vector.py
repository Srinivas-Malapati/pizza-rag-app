import os, pandas as pd
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

def get_retriever(
    csv_path="realistic_restaurant_reviews.csv",
    db_dir="./chroma_langchain_db",
    collection="restaurant_reviews",
    emb_model="mxbai-embed-large",
    top_k=5,
):
    df = pd.read_csv(csv_path)
    embeddings = OllamaEmbeddings(model=emb_model)

    add_docs = not os.path.exists(db_dir)
    vs = Chroma(collection_name=collection, persist_directory=db_dir, embedding_function=embeddings)

    if add_docs or vs._collection.count() == 0:
        docs, ids = [], []
        for i, r in df.iterrows():
            docs.append(Document(
                page_content=f"{r['Title']} {r['Review']}",
                metadata={"rating": r["Rating"], "date": r["Date"]},
            ))
            ids.append(str(i))
        vs.add_documents(docs, ids=ids)

    return vs.as_retriever(search_kwargs={"k": top_k})
