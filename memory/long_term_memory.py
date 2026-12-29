import os
import uuid
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load API key
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# Initialize Gemini client
gemini_client = genai.Client(api_key=api_key)

# Initialize ChromaDB
CHROMA_PATH = BASE_DIR / "chroma_memory"

chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

# Separate collection for real embeddings
memory_collection = chroma_client.get_or_create_collection(
    name="user_memory_gemini"
)


def generate_embedding(text, task_type="RETRIEVAL_DOCUMENT"):
    """
    Generate semantic embeddings using Gemini API.
    """

    response = gemini_client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values


import hashlib

def save_memory(memory_text):
    """
    Save a memory without creating exact duplicates.
    """

    memory_text = memory_text.strip()

    if not memory_text:
        return None

    # Generate a consistent ID for identical memories
    normalized_text = " ".join(memory_text.lower().split())

    memory_id = hashlib.sha256(
        normalized_text.encode("utf-8")
    ).hexdigest()

    # Check whether memory already exists
    existing = memory_collection.get(ids=[memory_id])

    if existing["ids"]:
        return memory_id

    # Generate real embedding using Gemini
    embedding = generate_embedding(
        memory_text,
        task_type="RETRIEVAL_DOCUMENT"
    )

    # Save memory to ChromaDB
    memory_collection.add(
        ids=[memory_id],
        documents=[memory_text],
        embeddings=[embedding]
    )
    return memory_id
    
def retrieve_memories(query, n_results=3, max_distance=0.70):
    """
    Retrieve relevant memories using semantic similarity.
    """

    count = memory_collection.count()

    if count == 0:
        return []

    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    results = memory_collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, count),
        include=["documents", "distances"]
    )

    relevant_memories = []

    for memory, distance in zip(
        results["documents"][0],
        results["distances"][0]
    ):
        if distance is not None and distance <= max_distance:
            relevant_memories.append(memory)

    return relevant_memories