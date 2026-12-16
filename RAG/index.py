# index.py: split every document in corpus/ into paragraphs and store them in a local Chroma collection.
import traceback
from pathlib import Path

import chromadb

CORPUS = Path("corpus")
client = chromadb.PersistentClient(path="chroma_db")      # a folder on disk; nothing leaves your machine


def build_index():
    collection = client.get_or_create_collection("notes")
    ids, chunks, sources = [], [], []
    for doc in sorted(CORPUS.glob("*.md")) + sorted(CORPUS.glob("*.txt")):
        paragraphs = [
            p.strip()
            for p in doc.read_text(encoding="utf-8").split("\n\n")
            if p.strip()
        ]
        for i, paragraph in enumerate(paragraphs):
            ids.append(f"{doc.stem}-{i}")
            chunks.append(paragraph)
            sources.append({"source": doc.name})
    if not chunks:
        print("Indexed 0 chunks: no .md or .txt files in corpus/.")
        return
    try:
        collection.upsert(ids=ids, documents=chunks, metadatas=sources)
    except Exception as e:
        print("[index:build_index]", e)
        traceback.print_exc()
        raise
    print(f"Indexed {len(chunks)} chunks from {len(set(s['source'] for s in sources))} files.")


if __name__ == "__main__":
    build_index()
