
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Embedding model
def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


# Create FAISS vector database
def create_vector_store(chunks):

    if not chunks:
        raise ValueError("No document chunks available.")

    embeddings = get_embedding_model()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


# Save FAISS database
def save_vector_store(vector_store, path="vectorstore"):

    vector_store.save_local(path)


# Load FAISS database
def load_vector_store(path="vectorstore"):

    embeddings = get_embedding_model()

    vector_store = FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


# Retrieve relevant documents
def retrieve_documents(vector_store, question, k=4):

    results = vector_store.similarity_search(
        question,
        k=k
    )

    return results


# Format retrieved documents
def format_context(documents):

    context = ""

    for document in documents:

        page = document.metadata.get("page", "Unknown")
        source = document.metadata.get("source", "Unknown")

        context += (
            f"\nSource: {source}"
            f"\nPage: {page}"
            f"\nContent: {document.page_content}\n"
        )

    return context
