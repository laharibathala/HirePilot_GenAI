
from langchain_huggingface import HuggingFaceEmbeddings


def get_embeddings():

    """
    Load the Hugging Face embedding model.

    This model converts text into numerical vectors
    for semantic search in our RAG application.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )

    return embeddings
