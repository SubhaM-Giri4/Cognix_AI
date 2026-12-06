import json
import os
import numpy

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv() 

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL = os.getenv("EMBED_MODEL")
KB_FOLDER = os.getenv("KB_FOLDER")
VECTOR_STORE = os.getenv("VECTOR_STORE")

def get_embedding(text):
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )
    return response.data[0].embedding

def cosine_similarity(A,B):
    dotproduct = numpy.dot(A,B)
    normA = numpy.linalg.norm(A)
    normB = numpy.linalg.norm(B)

    return dotproduct / (normA * normB)

def load_documents():
    documents = []
    for filename in sorted(os.listdir(KB_FOLDER)):

        if filename.endswith(".txt"):
            with open(os.path.join(KB_FOLDER, filename), "r", encoding="utf-8") as f:
               documents.append(
                   {
                     "source": filename, #tell ki information kis file se aayi thi.
                     "content": f.read()
                   }
               )

    return documents

# now Takes one file and create multiple chunks from it.One Section = One Chunk means lines se cut by chunks and add embedding
def chunk_each_document(document):
    chunks = []

    chunk_id = 0

    for part in document["content"].split("\n\n"):#we split by double new line to create chunks from the document
       eachpart = part.strip() #here we strip the part to remove any leading or trailing whitespace characters
       if eachpart:
           chunks.append(
                {
                    "chunk_id": chunk_id,
                    "source": document["source"],
                    "content": eachpart,
                    "embedding": get_embedding(eachpart)#add embedding for each chunk 
                }
            )
           chunk_id += 1

    return chunks

#loads the knowledge base and create chunks from each document
def create_chunks():
    documents = load_documents()
    chunks = []

    for doc in documents:
        chunks.extend(chunk_each_document(doc))

    return chunks


def save_vector_store(chunks):
    with open(VECTOR_STORE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)

def load_vector_store():
        with open(VECTOR_STORE, "r", encoding="utf-8") as f:
            return json.load(f)

#now lets do main calling to create chunks and save them to vector store or load them from vector store if already exists

def load_or_create_chunks():
    if os.path.exists(VECTOR_STORE):
        chunks = load_vector_store()
        print(f"Loaded {len(chunks)} chunks from the {VECTOR_STORE} file.")
        return chunks
    else:
        chunks = create_chunks()
        save_vector_store(chunks)
        print(f"Created and embedded {len(chunks)} chunks and saved to {VECTOR_STORE} file.")

        return chunks


#now finally call it
chunks = load_or_create_chunks()


#Search method to search the top_k chunks for a user_query

def search_chunks(user_query, chunks, top_k=3):
    query_embedding = get_embedding(user_query) # embeding for the user query
    result = []

    for it in chunks:

        similarity_score = cosine_similarity(query_embedding, it["embedding"]) # Calculate cosine similarity between the query embedding and the chunk's embedding

        result.append(
            {
                "chunk_id": it["chunk_id"],
                "source": it["source"],
                "content": it["content"],
                "similarity_score": similarity_score,
                "size": len(it["content"])
            }
        )

    result.sort(key=lambda x: x["similarity_score"], reverse=True)# see key lambda is used because we want to sort the result based on the similarity score in descending order. this is lambda func is needed as many keys like source,score etc there but we only care about the similarity score for sorting. we also reverse = true we want in descending order so that the most similar chunks appear first in the result list.

    return result[:top_k]
