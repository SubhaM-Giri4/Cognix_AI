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
