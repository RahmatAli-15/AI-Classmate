import os
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY, LLM_MODEL, EMBED_MODEL, DB_FAISS_PATH

class RAGAgent:
    def __init__(self, load_vectorstore=True):
        self.llm = ChatGroq(
            model=LLM_MODEL, 
            api_key=GROQ_API_KEY, 
            temperature=0.2, 
            max_tokens=700
        )

        self.emb = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
        self.vector = None
        
        if load_vectorstore:
            self.load_vectorstore()

    def load_vectorstore(self):
        if not os.path.exists(DB_FAISS_PATH):
            raise FileNotFoundError(
                f"FAISS DB not found at {DB_FAISS_PATH}. Run build_vectorstore.py first."
            )
        self.vector = FAISS.load_local(
            DB_FAISS_PATH, 
            self.emb, 
            allow_dangerous_deserialization=True
        )

    def retrieve_context(self, query, k=3):
        if self.vector is None:
            raise RuntimeError("Vectorstore not loaded.")

        retriever = self.vector.as_retriever(search_kwargs={"k": k})
        docs = retriever.invoke(query)

        # fix: ensure empty retrieval does NOT break responses
        if not docs:
            return ""

        combined = "\n\n".join([d.page_content for d in docs])
        return combined

    def answer(self, question, use_context=True):
        if use_context:
            context = self.retrieve_context(question, k=3)

            # -----------------------------
            # 1. Detect irrelevant context
            # -----------------------------
            # If NO context OR too many symbols OR too few letters → ignore context
            symbol_ratio = sum(not c.isalnum() and not c.isspace() for c in context) / (len(context) + 1)
            alpha_ratio = sum(c.isalpha() for c in context) / (len(context) + 1)

            if (not context.strip()) or symbol_ratio > 0.25 or alpha_ratio < 0.20:
                # Fallback general explanation
                fallback = f"""
    You are a Class 12 Chemistry teacher.
    Explain the following topic in simple language with bullet points and one example:

    Topic: {question}

    Do NOT mention that context was missing. Just explain clearly.
    """
                res = self.llm.invoke(fallback)
                return (res.content or "").strip()

            # -----------------------------
            # 2. Normal RAG answer
            # -----------------------------
            prompt_text = (
                "You are a Class 12 Chemistry tutor. Use ONLY the CONTEXT below to answer the question.\n"
                "If the context looks like puzzles, symbols, or irrelevant content, IGNORE it and explain normally.\n\n"
                f"CONTEXT:\n{context}\n\n"
                f"QUESTION:\n{question}\n"
            )

            res = self.llm.invoke(prompt_text)
            return (res.content or "").strip() or "I could not find a clear answer."

        else:
            return (self.llm.invoke(question).content or "").strip()
