from ollama import chat


def ask_llm(question: str, context: str = ""):

    prompt = f"""
You are an AI Knowledge Base Assistant.

Answer ONLY using the information provided below.

If the answer is not found in the document, reply exactly:

"I could not find that information in the uploaded document."

Document:
{context}

Question:
{question}

Answer:
"""

    response = chat(
        model="mistral",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]