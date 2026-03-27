from src.state import EmailState

def route_email(state: EmailState) -> str:
    """
    Determines the next node based on the classification result.
    Returns:
        "spam": If the LLM flagged the email as spam.
        "legitimate": If the email flagged the email as valid.
    """

    if state.get("is_spam"):
        return "spam"
    else:
        return "legitimate"