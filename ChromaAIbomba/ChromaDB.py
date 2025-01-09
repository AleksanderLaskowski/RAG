import os
import shutil
import Function as f
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

collection_name = "my_collection"

fileFolderPath = "./data"
files = f.load_files(fileFolderPath)

chromaFileSavePath = r"./chromaSaveFile"

os.environ["CUDA_VISIBLE_DEVICES"] = "0"
os.environ["TORCH_DEVICE_DEFAULT"] = "cuda"

def start():
    if os.path.exists(chromaFileSavePath):
        shutil.rmtree(chromaFileSavePath)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    db = Chroma.from_documents(files, embeddings, persist_directory=chromaFileSavePath)

    while True:
        query = input("Ask me a question: ")
        result = db.similarity_search(query)
        print(result[0].page_content)

        db.add_texts(texts=[result[0].page_content], metadatas=[{"type": "result"}])

start()


