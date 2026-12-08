
from rag.retriever import get_retrieved_context


def get_career_context(query, k=3):
    """
    Retrieve relevant career knowledge
    from the ChromaDB vector database.
    """

    try:
        context = get_retrieved_context(
            query=query,
            k=k
        )

        return context

    except Exception as e:
        print(f"RAG Retrieval Error: {e}")
        return "No additional career knowledge available."
