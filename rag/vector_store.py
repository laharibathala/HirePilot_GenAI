
import os
from langchain_chroma import Chroma

from rag.document_loader import load_and_split_documents
from rag.embeddings import get_embeddings


CHROMA_DB_PATH = "data/chroma_db"
COLLECTION_NAME = "hirepilot_career_knowledge"


def create_vector_store():

    print("Loading career knowledge documents...")

    documents = load_and_split_documents()

    if not documents:
        raise ValueError("No career knowledge documents found.")

    print("Loading embedding model...")

    embeddings = get_embeddings()

    print("Creating ChromaDB vector store...")

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH
    )

    print(f"Total chunks stored: {len(documents)}")

    return vector_store


def get_vector_store():

    embeddings = get_embeddings()

    os.makedirs(CHROMA_DB_PATH, exist_ok=True)

    # Connect to existing database
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_PATH
    )

    # Check whether collection contains documents
    if vector_store._collection.count() == 0:

        print("ChromaDB is empty. Creating vector database...")

        vector_store = create_vector_store()

    else:

        print("Existing ChromaDB database found.")

    return vector_store
