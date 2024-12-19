import chromadb
import Function as f

client = chromadb.Client()

collection = client.create_collection("my_collection")
files = f.catch_txt_files("./data")

for file in files:
    # print(file, files[file])
    collection.add(ids=[file], documents=[files[file]])

for file in files:
    print(collection.get(ids=[file]))

