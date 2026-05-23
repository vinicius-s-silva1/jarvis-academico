import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def carregar_documentos():

    documentos = []

    pasta = "data"

    arquivos = os.listdir(pasta)

    for arquivo in arquivos:

        if arquivo.endswith(".pdf"):

            caminho = os.path.join(pasta, arquivo)

            loader = PyPDFLoader(caminho)

            docs = loader.load()

            documentos.extend(docs)

    return documentos


def criar_rag():

    documentos = carregar_documentos()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documentos)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    banco = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory="banco/chroma"
    )

    return banco


def buscar_material(pergunta):

    banco = criar_rag()

    resultados = banco.similarity_search(
        pergunta,
        k=3
    )

    texto = ""

    for r in resultados:

        texto += r.page_content + "\n"

    return texto