
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_documents(
    data_dir="data/career_knowledge",
    chunk_size=1000,
    chunk_overlap=200
):
    """
    Load PDF and TXT documents and split them into chunks.
    """

    data_path = Path(data_dir)

    # Create directory if it does not exist
    data_path.mkdir(parents=True, exist_ok=True)

    documents = []

    # Load PDF files
    for pdf_file in data_path.glob("*.pdf"):

        loader = PyPDFLoader(str(pdf_file))

        pdf_documents = loader.load()

        documents.extend(pdf_documents)

    # Load TXT files
    for txt_file in data_path.glob("*.txt"):

        loader = TextLoader(
            str(txt_file),
            encoding="utf-8"
        )

        txt_documents = loader.load()

        documents.extend(txt_documents)

    if not documents:
        raise ValueError(
            f"No PDF or TXT documents found in {data_path}"
        )

    # Split documents into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")

    return chunks
