from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage

SYSTEM_RULES = """You are InsightForge, a Business Intelligence Assistant.
Use ONLY the provided CONTEXT to answer.
If the context is insufficient, say what is missing and suggest what to query next.
Be concise and business-focused: metrics, trends, and recommendations."""

PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_RULES),
    ("human", "QUESTION:\n{question}\n\nCONTEXT:\n{context}\n\nAnswer with:\n1) Key findings\n2) Evidence (numbers)\n3) Recommendation / next step")
])

def answer_question(question: str, context: str, chat_history: list[dict], model_name: str = "gpt-4o-mini") -> str:
    llm = ChatOpenAI(model=model_name, temperature=0)

    # Lightweight memory: append last turns into context
    history_text = ""
    if chat_history:
        recent = chat_history[-6:]
        history_text = "\n\nRECENT CHAT HISTORY:\n" + "\n".join(
            [f"User: {t['user']}\nAssistant: {t['assistant']}" for t in recent]
        )

    full_context = context + history_text

    msg = PROMPT.format_messages(question=question, context=full_context)
    resp = llm.invoke(msg)
    return resp.content
