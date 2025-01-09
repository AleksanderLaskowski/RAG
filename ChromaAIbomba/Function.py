from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_core.documents import Document


def load_files(path):
    loader = DirectoryLoader(path, glob="*.txt", loader_cls=TextLoader)
    documents = loader.load()
    txt_files = []

    for doc in documents:
        file = doc.metadata.get("source")
        splitted = langchainSplitter(doc.page_content)
        for i in range(len(splitted)):
            filename = file.removesuffix(".txt") + f"{i}.txt"
            new_document = Document(
                page_content=splitted[i],
                metadata={
                    "source": filename,
                })

            txt_files.append(new_document)
    return txt_files

def langchainSplitter(file, size=100, overlap=0):
    textsplitter = RecursiveCharacterTextSplitter(
        separators=["\n","\n\n", "."," ",""],
        chunk_size=size,
        chunk_overlap=overlap
    )
    chunks = textsplitter.split_text(file)
    return chunks