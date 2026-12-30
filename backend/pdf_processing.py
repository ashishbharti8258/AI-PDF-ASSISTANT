from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def extract_pdf_text(pdf_file):
    """Extract text from an uploaded PDF."""

    reader = PdfReader(pdf_file)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            document = Document(
                page_content=text,
                metadata={
                    "source": pdf_file.name,
                    "page": page_number
                }
            )

            documents.append(document)

    return documents


def split_documents(documents):
    """Split PDF text into smaller chunks."""

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks
