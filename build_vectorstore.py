from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import DATA_PATH, DB_FAISS_PATH, EMBED_MODEL

print("[INFO] Loading PDFs...")
loader = DirectoryLoader(DATA_PATH, glob="*.pdf", loader_cls=PyPDFLoader)
docs = loader.load()
print(f"[INFO] Loaded {len(docs)} pages.")

print("[INFO] Splitting text...")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=80)
chunks = splitter.split_documents(docs)
print(f"[INFO] Created {len(chunks)} chunks.")

print("[INFO] Loading embedding model...")
emb = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

print("[INFO] Building FAISS database...")
db = FAISS.from_documents(chunks, emb)
db.save_local(DB_FAISS_PATH)

print(f"[SUCCESS] Vector DB saved at {DB_FAISS_PATH}")
