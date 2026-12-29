import os
import hashlib
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

gemini_client = genai.Client(api_key=api_key)

CHROMA_PATH = BASE_DIR / "chroma_memory"

chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

# Separate collection for document knowledge
document_collection = chroma_client.get_or_create_collection(
    name="document_knowledge",
    embedding_function=None
)


def generate_document_embedding(text, task_type="RETRIEVAL_DOCUMENT"):

    response = gemini_client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values


def store_document_chunks(chunks, filename):

    if not chunks:
        return 0

    saved_count = 0

    for index, chunk in enumerate(chunks):

        # Stable ID prevents duplicate chunks
        chunk_id = hashlib.sha256(
            f"{filename}:{index}:{chunk}".encode("utf-8")
        ).hexdigest()

        existing = document_collection.get(ids=[chunk_id])

        if existing["ids"]:
            continue

        embedding = generate_document_embedding(chunk)

        document_collection.add(
            ids=[chunk_id],
            documents=[chunk],
            embeddings=[embedding],
            metadatas=[{
                "filename": filename,
                "chunk_index": index
            }]
        )

        saved_count += 1

    return saved_count


def retrieve_document_chunks(query, n_results=3):

    count = document_collection.count()

    if count == 0:
        return []

    query_embedding = generate_document_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    results = document_collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, count),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_chunks = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved_chunks.append({
            "text": document,
            "filename": metadata["filename"],
            "distance": distance
        })

    return retrieved_chunks