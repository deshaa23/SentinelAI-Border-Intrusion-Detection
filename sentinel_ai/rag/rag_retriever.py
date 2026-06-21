from sentinel_ai.rag.chroma_store import (
    collection
)

def retrieve_intelligence(query):

    result = collection.query(
        query_texts=[query],
        n_results=2
    )

    docs = []

    for i, text in enumerate(
        result["documents"][0]
    ):

        docs.append({

            "title":
            f"Protocol {i+1}",

            "score":
            0.95 - i*0.05,

            "text":
            text,

            "tags":
            ["border", "security"]
        })

    return docs