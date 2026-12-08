
from rag.vector_store import get_vector_store


def retrieve_relevant_documents(query, k=3):

    """
    Retrieve the most relevant documents
    from ChromaDB based on the user query.
    """

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    # Connect to ChromaDB
    vector_store = get_vector_store()

    # Search for relevant document chunks
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    # Retrieve matching documents
    documents = retriever.invoke(query)

    return documents


def get_retrieved_context(query, k=3):

    """
    Convert retrieved documents into a single context string.
    """

    documents = retrieve_relevant_documents(query, k)

    if not documents:
        return "No relevant information found."

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    return context
