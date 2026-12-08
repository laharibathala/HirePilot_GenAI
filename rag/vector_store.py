
from langchain_chroma import Chroma

from rag.document_loader import load_and_split_documents
from rag.embeddings import get_embeddings


# Persistent database location
CHROMA_DB_PATH = "data/chroma_db"

COLLECTION_NAME = "hirepilot_career_knowledge"


def create_vector_store():

    """
    Load documents, generate embeddings,
    and store them in ChromaDB.
    """

    print("Loading career knowledge documents...")

    documents = load_and_split_documents()

    print("Loading embedding model...")

    embeddings = get_embeddings()

    print("Creating ChromaDB vector store...")

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH
    )

    print("Documents successfully stored in ChromaDB!")

    print(f"Total chunks stored: {len(documents)}")

    return vector_store


def get_vector_store():

    """
    Connect to the existing persistent ChromaDB.
    """

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_PATH
    )

    return vector_store
