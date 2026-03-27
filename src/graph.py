from langgraph.graph import StateGraph, START, END
from src.state import EmailState
from src.edges import route_email
from src.nodes import (
    read_email,
    classify_email,
    handle_spam,
    draft_response,
    notify_mr_vishal
)

def create_graph():
    # Initialize the Graph with the state schema
    email_graph=StateGraph(EmailState)

    # Add nodes
    email_graph.add_node("read_email", read_email)
    email_graph.add_node("classify_email", classify_email)
    email_graph.add_node("handle_spam", handle_spam)
    email_graph.add_node("draft_response", draft_response)
    email_graph.add_node("notify_mr_vishal", notify_mr_vishal)

    # Start the edge
    email_graph.add_edge(START, "read_email")
    email_graph.add_edge("read_email","classify_email")

    # Add conditional edge
    email_graph.add_conditional_edges(
        "classify_email",
        route_email,
        {
            "spam":"handle_spam",
            "legitimate":"draft_response"
        }
    )

    email_graph.add_edge("handle_spam", END)
    email_graph.add_edge("draft_response","notify_mr_vishal")
    email_graph.add_edge("notify_mr_vishal", END)

    return email_graph.compile()