from langchain_groq import ChatGroq
from config import LLM_MODEL

FALLBACK = "Not found in university rules. Please try another question."

def generate_answer(question, docs, api_key):
    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""You are a University Help Desk assistant.
Answer ONLY using the context below. Do not use outside knowledge. Do not guess.
If the question is irrelevant, or the answer is not clearly in the context, reply with exactly this sentence and nothing else:
{FALLBACK}

Keep the answer clear, short and helpful.

Context:
{context}

Question: {question}
Answer:"""

    llm = ChatGroq(model=LLM_MODEL, api_key=api_key, temperature=0)
    response = llm.invoke(prompt)
    return response.content.strip()
