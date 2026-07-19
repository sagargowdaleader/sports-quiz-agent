import chromadb

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="sports_facts"
)

def store_facts(facts):
    for i, fact in enumerate(facts):
        collection.add(
            documents=[fact],
            ids=[str(i)]
        )

def get_facts(query, n_results=3):
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results["documents"][0]