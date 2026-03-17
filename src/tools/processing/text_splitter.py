from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_text(
    text : str,
    chunk_size:int = 1000,
    chunk_overlap:int = 150,
    metadata:dict | None = None,
) -> list[Document]:
    
    """ Split the raw text into overlaping chunks for LLM processing.
    Returns langchain documents object with optional metadata"""
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    
    docs = splitter.create_documents(
        texts=[text],
        metadatas=[metadata or {}],
    )
    
    return docs


def split_documents(
    documents: list[Document],
    chunk_size:int = 1000,
    chunk_overlap:int = 150,
) -> list[Document]:
    
    """ Split list of documents into smaller chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    return splitter.split_documents(documents=documents)
