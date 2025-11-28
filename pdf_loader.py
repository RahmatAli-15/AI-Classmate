from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader

def load_pdfs_from_dir(path):
    """
    Load PDF pages as LangChain documents from given directory.
    """
    loader = DirectoryLoader(path, glob="*.pdf", loader_cls=PyPDFLoader)
    docs = loader.load()
    return docs
