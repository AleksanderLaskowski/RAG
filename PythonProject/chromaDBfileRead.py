import chromadb
# wszystko ma być po angielsku. zakaz używania polskiego
from funkcjeDoChromaDB import readtextfiles, chunksplitter, getembedding

chromaclient = chromadb.HttpClient(host="localhost", port=8000)
# Nie można robić hardcoded ścieżek do plików. To powinna być ścieżka względna.
textdocspath = r"C:\Users\olekc\danedoTestu"
text_data = readtextfiles(textdocspath)

if any(collection.name == "buildragwithpython" for collection in chromaclient.list_collections()):
    chromaclient.delete_collection("buildragwithpython")

collection = chromaclient.get_or_create_collection(name="buildragwithpython",
                                                   metadata={"hnsw:space": "cosine"})

for filename, text in text_data.items():
    chunks = chunksplitter(text)
    embeds = getembedding(chunks)
    chunknumber = list(range(len(chunks)))
    ids = [filename + str(index) for index in chunknumber]
    metadatas = [{"source": filename} for index in chunknumber]
    collection.add(ids=ids, documents=chunks, embeddings=embeds, metadatas=metadatas)


while True:
    user_input = input("Ask your question: ")
    query_embedding = getembedding([user_input])

    results = print(collection.query(
        query_embeddings=query_embedding,
        n_results=1,
    ))
