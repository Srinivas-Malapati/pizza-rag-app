# 🍕 Pizza Reviews Q&A (Ollama + LangChain + Chroma)

A minimal **Retrieval-Augmented Generation (RAG)** demo using:

- [Streamlit](https://streamlit.io/) for the UI  
- [LangChain](https://python.langchain.com/) for chaining prompts + retriever  
- [Chroma](https://www.trychroma.com/) as vector database  
- [Ollama](https://ollama.com/) to run local LLMs and embedding models  

Users can ask natural questions about a pizza restaurant.  
Answers are grounded in real reviews stored in a vector database.

---

## 📸 Screenshot

<p align="center">
  <img src="assets/screenshot.png" alt="App Screenshot" width="700"/>
</p>

*(replace `assets/screenshot.png` with your actual screenshot path — you can drop a screenshot into an `assets/` folder in your repo)*

---

## 📂 Project Structure
```
.
├── app.py                # Streamlit app (UI + Q&A)
├── vector.py             # Vector store setup & retriever
├── realistic_restaurant_reviews.csv   # Sample dataset
├── requirements.txt      # Python dependencies
├── assets/
│   └── screenshot.png    # UI screenshot (add this yourself)
└── README.md             # This file
```

---

## ⚙️ Setup

### 1. Install Ollama
- [Download Ollama](https://ollama.com/download)  
- Start the server:
```bash
ollama serve
```

- Pull the required models:
```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

### 2. Create environment & install deps
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add dataset
Make sure you have a `realistic_restaurant_reviews.csv` in the project root with at least these columns:

| Title | Review | Rating | Date |
|-------|--------|--------|------|
| "Best Pizza" | "The crust was amazing..." | 5 | 2024-07-01 |

---

## 🚀 Run the App
```bash
streamlit run app.py
```

Then open the URL in your browser (usually http://localhost:8501).

---

## 🎛 Features
- Simple **Q&A chat box** about the restaurant  
- **Top-K slider** (choose how many reviews to search)  
- **Sources shown** under each answer for transparency  

---

## 🛠 Example
**Question:**  
> Do they have good gluten-free options?

**Answer (generated):**  
> Yes, several reviews mention that the gluten-free crust is tasty and well-prepared. One reviewer said, *“The GF crust was the best I’ve had in town.”*

---

## 📌 Notes
- First run: the CSV will be embedded and stored in a local `chroma_langchain_db` folder.  
- Next runs: it just loads the saved index (faster).  
- Update CSV? → Delete the `chroma_langchain_db` folder and restart.  

---

🙌 Have fun building with LLMs, embeddings, and Streamlit!  
