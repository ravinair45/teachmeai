from backend.services.pdf_loader import vector_db
from backend.services.llm import llm
from backend.services.prompts import SYSTEM_PROMPT, PROMPT_TEMPLATE


def ask_question(question: str, class_name: str, subject: str):

    # Retrieve relevant chunks
    results = vector_db.similarity_search(
        question,
        k=4,
        filter={
            "$and": [
                {"class": class_name},
                {"subject": subject},
            ]
        },
    )

    # No matching content
    if not results:
        return {
            "answer": "I couldn't find anything in the selected textbook.",
            "sources": [],
        }

    # Build context
    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    # Create prompt
    prompt = PROMPT_TEMPLATE.format(
        system_prompt=SYSTEM_PROMPT,
        context=context,
        question=question,
    )

    # Ask Ollama
    response = llm.invoke(prompt)

    # Prepare sources
    sources = []

    seen = set()

    for doc in results:

        key = (
            doc.metadata["book"],
            doc.metadata["page"],
        )

        if key not in seen:
            seen.add(key)

            sources.append({
                "book": doc.metadata["book"],
                "page": doc.metadata["page"] + 1,
            })

    return {
        "answer": response.content,
        "sources": sources,
    }