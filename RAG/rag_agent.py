# rag_agent.py: a Pydantic AI agent that answers only from your notes, retrieving relevant
# passages from Chroma before every call and putting them directly in the prompt.
import os
import sys
import traceback

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")

import chromadb
from pydantic_ai import Agent, UsageLimits
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.ollama import OllamaProvider

collection = chromadb.PersistentClient(path="chroma_db").get_or_create_collection("notes")

model = OpenAIChatModel(
    os.environ.get("MODEL", "qwen2.5:3b"),
    provider=OllamaProvider(base_url=os.environ.get("BASE_URL", "http://localhost:11434/v1")),
)

agent = Agent(
    model,
    instructions=(
        "You answer questions about the user's notes. "
        "Answer only from the retrieved passages included in the prompt. "
        "Name the source file in brackets for each fact you state. "
        "If the passages do not contain the answer, say: I could not find that in your notes."
    ),
    model_settings={"temperature": 0.0, "seed": 42},
)


def search_notes(query: str, n_results: int = 5) -> str:
    """Retrieves the most relevant passages from the notes collection.

    Args:
        query: What to search for, in plain words.
        n_results: How many passages to retrieve.
    """
    try:
        hits = collection.query(query_texts=[query], n_results=n_results)
    except Exception as e:
        print("[rag_agent:search_notes]", e)
        traceback.print_exc()
        raise
    return "\n\n".join(
        f"[{meta['source']}] {text}"
        for text, meta in zip(hits["documents"][0], hits["metadatas"][0])
    )


def build_prompt(question: str, passages: str) -> str:
    """Puts the retrieved passages directly in the prompt for the model."""
    return f"Retrieved passages:\n\n{passages}\n\nQuestion: {question}"


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "When are office hours?"
    try:
        passages = search_notes(question)
        prompt = build_prompt(question, passages)
        result = agent.run_sync(prompt, usage_limits=UsageLimits(request_limit=4))
    except Exception as e:
        print("[rag_agent:main]", e)
        traceback.print_exc()
        raise
    print("QUESTION:", question)
    print("MODEL:", os.environ.get("MODEL", "qwen2.5:3b"))
    print("COLLECTION COUNT:", collection.count())
    print(result.output)
