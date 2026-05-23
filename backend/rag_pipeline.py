from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


def process_pdf(pdf_path):

    # Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # Split text into chunks
    text_splitter = CharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    docs = text_splitter.split_documents(documents)

    # Free HuggingFace embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create vector database
    vectorstore = FAISS.from_documents(
        docs,
        embeddings
    )

    return vectorstore


def ask_question(vectorstore, question):

    # Search similar chunks
    docs = vectorstore.similarity_search(
        question,
        k=3
    )

    # Combine text
    context = " ".join([
        doc.page_content for doc in docs
    ])

    # Clean text
    context = context.replace("\n", " ")
    context = context.replace("\t", " ")

    # Remove extra spaces
    context = " ".join(context.split())

    # Return cleaned answer
    return context[:1000]