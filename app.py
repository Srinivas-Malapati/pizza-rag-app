import streamlit as st
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

from vector import get_retriever

GEN_MODEL = "llama3.2"

st.set_page_config(page_title="Pizza Q&A", page_icon="🍕")
st.title("🍕 Pizza Reviews Q&A (mini)")
st.caption("Ollama + Chroma + LangChain")

# --- Controls ---
with st.sidebar:
    top_k = st.slider("Top-K reviews", min_value=2, max_value=10, value=5, step=1)

# build retriever with chosen K
retriever = get_retriever(top_k=top_k)

llm = OllamaLLM(model=GEN_MODEL)
prompt = ChatPromptTemplate.from_template("""
You are an expert on a pizza restaurant. Use only the reviews below.
If the reviews don't have the answer, say so briefly.

Reviews:
{reviews}

Question: {question}
Answer:
""")

def fmt(docs):
    items = []
    for d in docs:
        rating = d.metadata.get('rating', '?')
        date = d.metadata.get('date', '?')
        text = d.page_content[:300] + ("…" if len(d.page_content) > 300 else "")
        items.append(f"- ({rating}⭐ {date}) {text}")
    return "\n\n".join(items)

q = st.text_input("Ask a question (e.g., 'Do they have gluten-free options?')")
if st.button("Ask") and q:
    docs = retriever.invoke(q)
    reviews_txt = fmt(docs)
    answer = (prompt | llm).invoke({"reviews": reviews_txt, "question": q})

    st.markdown("**Answer**")
    st.write(answer)

    with st.expander("See retrieved reviews"):
        for d in docs:
            st.write(f"⭐ {d.metadata.get('rating','?')} • {d.metadata.get('date','?')}")
            preview = d.page_content
            st.write(preview if len(preview) <= 500 else preview[:500] + "…")
