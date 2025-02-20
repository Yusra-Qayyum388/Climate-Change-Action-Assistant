# import os

# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import Pinecone
# from reader import pdf_doc_loader
# from utils import PineconeCredentials, init_pinecone
# from dotenv import load_dotenv
# import pinecone

# load_dotenv()


# def ingest_docs(pinecone_env: PineconeCredentials) -> None:
#     """
#     Ingest documents into Pinecone vector index after processing and embedding.

#     Parameters:
#     - pinecone_env (PineconeCredentials): Pinecone environment credentials.

#     Returns:
#     - None

#     Side Effects:
#     - Loads vectors into the Pinecone index.
#     """
#     pinecone.init(
#         api_key=os.getenv("PINECONE_API_KEY"), environment=pinecone_env.environment_region
#     )
    
#     pdf_directory = "pdfs"

#     raw_docs = pdf_doc_loader(pdf_directory)

#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=200, chunk_overlap=50, separators=["\n\n", "\n", " ", ""]
#     )

#     documents = text_splitter.split_documents(raw_docs)

#     embeddings = OpenAIEmbeddings(openai_api_key=os.getenv  ("OPENAI_API_KEY"))

#     Pinecone.from_documents(
#         documents=documents, embedding=embeddings, index_name=pinecone_env.index_name
#     )

#     print("Successfully loaded vectors in Pinecone.")


# if __name__ == "__main__":
#     pinecone_env = init_pinecone()

#     ingest_docs(pinecone_env)



import os
from langchain_community.embeddings import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Pinecone
from reader import pdf_doc_loader
from utils import PineconeCredentials, init_pinecone
from dotenv import load_dotenv
import pinecone

load_dotenv()

def ingest_docs(pinecone_env: PineconeCredentials) -> None:
    """
    Ingest documents into Pinecone vector index after processing and embedding.

    Parameters:
    - pinecone_env (PineconeCredentials): Pinecone environment credentials.

    Returns:
    - None

    Side Effects:
    - Loads vectors into the Pinecone index.
    """
    # Initialize Pinecone client
    pc = pinecone.Pinecone(
        api_key=os.getenv("PINECONE_API_KEY")
    )

    # Check if the index exists; if not, create it
    if pinecone_env.index_name not in pc.list_indexes().names():
        pc.create_index(
            name=pinecone_env.index_name,
            dimension=1536,  # Adjust this based on your embedding dimensions
            metric='cosine',  # Choose the appropriate metric
            spec=pinecone.ServerlessSpec(
                cloud='aws',
                region=pinecone_env.environment_region
            )
        )

    # Connect to the index
    index = pc.Index(pinecone_env.index_name)

    pdf_directory = "pdfs"
    raw_docs = pdf_doc_loader(pdf_directory)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=200, chunk_overlap=50, separators=["\n\n", "\n", " ", ""]
    )
    documents = text_splitter.split_documents(raw_docs)

    embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))

    # Ingest documents into the Pinecone index
    Pinecone.from_documents(
        documents=documents,
        embedding=embeddings,
        index_name="climate-changes"  # Pass the index instance instead of index_name
    )

    print("Successfully loaded vectors into Pinecone.")

if __name__ == "__main__":
    pinecone_env = init_pinecone()
    ingest_docs(pinecone_env)
