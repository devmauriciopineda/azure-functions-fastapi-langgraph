from app.agents.state import State
from app.core.config import settings
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", google_api_key=settings.google_api_key
)


def query_llm(state: State):
    question = state.question
    prompt = (
        "Dada la pregunta del usuario, elabora un plan conciso"
        "para investigar el tema en Internet y elaborar "
        "un documento corto sobre él (Máximo 3 páginas).\n"
        "Respuesta esperada: Una lista numerada con los parágrafos "
        "que debería tener el documento."
        f"Pregunta: {question}"
    )
    print(prompt)
    plan = llm.invoke(prompt).content
    return {"plan": plan}


graph = StateGraph(State)

graph.add_node("llm", query_llm)

graph.add_edge("__start__", "llm")
graph.add_edge("llm", "__end__")

compiled_graph = graph.compile()

compiled_graph.get_graph().print_ascii()
