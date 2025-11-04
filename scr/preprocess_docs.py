from haystack.nodes import PreProcessor, EmbeddingRetriever
from haystack.utils import convert_files_to_docs
from haystack.document_stores import FAISSDocumentStore
from sqlalchemy import create_engine
import os
from pathlib import Path
from typing import List, Union

# pre-process docs
def preprocess_docs(doc_dir: Union[str, Path]) -> List:
    """
    Preprocess documents from a directory for embedding and retrieval.

    Args:
        doc_dir: Path to directory containing documents to process

    Returns:
        List of preprocessed document objects
    """
    all_docs = convert_files_to_docs(dir_path=doc_dir)
    preprocessor = PreProcessor(
        clean_empty_lines=True,
        clean_whitespace=True,
        clean_header_footer=False,
        split_by="word",
        split_respect_sentence_boundary=True,
        split_overlap=30,
        split_length=100
    )
    docs = preprocessor.process(all_docs)
    print(f"n_files_input: {len(all_docs)}\nn_docs_output: {len(docs)}")
    return docs

# create FAISS
def vector_stores(docs: List) -> FAISSDocumentStore:
    """
    Create a FAISS vector store and write documents to it.

    Args:
        docs: List of preprocessed documents to store

    Returns:
        Configured FAISSDocumentStore instance with documents loaded
    """
    # Use relative path from project root
    project_root = Path(__file__).parent.parent
    db_path = project_root / "database" / "database.db"

    # Ensure database directory exists
    db_path.parent.mkdir(parents=True, exist_ok=True)

    sql_url = f'sqlite:///{db_path}'

    engine = create_engine(sql_url)
    try:
        # Attempt to drop the table
        engine.execute("DROP TABLE document")
    except Exception as e:
        # Catch any exceptions, likely due to the table not existing
        print(f"Exception occurred while trying to drop the table: {e}")

    document_store = FAISSDocumentStore(sql_url=sql_url, faiss_index_factory_str="Flat", embedding_dim=768)
    document_store.write_documents(docs)

    return document_store

def generate_embeddings(document_store: FAISSDocumentStore) -> EmbeddingRetriever:
    """
    Generate embeddings for documents in the store using a sentence transformer model.

    Args:
        document_store: The document store to generate embeddings for

    Returns:
        Configured EmbeddingRetriever instance
    """
    retriever = EmbeddingRetriever(
        document_store=document_store,
        embedding_model="sentence-transformers/all-mpnet-base-v2"
    )
    document_store.update_embeddings(retriever)
    return retriever