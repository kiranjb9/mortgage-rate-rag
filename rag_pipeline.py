from uuid import uuid4
from dotenv import load_dotenv
from pathlib import Path

from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser



load_dotenv()

# Constants
CHUNK_SIZE = 1000
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
VECTORSTORE_DIR = Path(__file__).parent / "resources/vectorstore"
COLLECTION_NAME = "real_estate"

llm = None
vector_store = None

def initialize_components():
    global llm, vector_store

    if llm is None:
        llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0, max_tokens=500)

        if vector_store is None:
            ef = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL,
                                       model_kwargs={"trust_remote_code": "True"}) # 
            vector_store = Chroma(collection_name=COLLECTION_NAME,
                                  embedding_function=ef,
                                  persist_directory=str(VECTORSTORE_DIR))

def process_urls(urls):
    yield ("Initializing components...")
    initialize_components()

    yield ("Resetting vector store...")
    vector_store.reset_collection()

    yield ("Loading data..")
    loader = UnstructuredURLLoader(urls=urls)
    yield (f"Loaded {len(loader.load())} documents....")

    yield ("Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,
                                                   separators=["\n\n", "\n", ".", " "]
                                                   )
    docs = text_splitter.split_documents(loader.load())
    # print (f"Created {len(docs)} document chunks. : {docs[0:2]}")

    yield ("Adding documents to vector store...")
    uuids = [str(uuid4()) for _ in range(len(docs))]
    vector_store.add_documents(docs, ids=uuids)

    yield ("Done adding docs to vector store.")

def generate_answers(query):
    if vector_store is None or llm is None:
        raise ValueError("Components not initialized. Please run process_urls first.")

    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    docs = retriever.invoke(query)

    prompt = ChatPromptTemplate.from_template(
        """
        Answer the question using ONLY the provided context.
        If the answer is not present, say "I don't know".

        Context:
        {context}

        Question:
        {question}
        """
    )

    context_text = "\n\n".join(doc.page_content for doc in docs)

    chain = (
        prompt
        | llm
        | StrOutputParser()
    )

    answer = chain.invoke({
        "context": context_text,
        "question": query
    })

    return answer, docs


if __name__ == "__main__":
    urls = [
        "https://www.freddiemac.com/pmms",
        "https://fred.stlouisfed.org/series/MORTGAGE30US",
        "https://www.cnbc.com/2025/12/17/mortgage-rates-moved-higher-after-fed-rate-cut.html"
    ]

    process_urls(urls)

    answer, docs = generate_answers("Tell me what was the 30 year fixed mortgage rate along with date?")

    print("Answer:")
    print(answer)

    sources = list(set(doc.metadata.get("source", "") for doc in docs))

    if sources:
        print("Sources:")
        for src in sources:
            print("-", src)