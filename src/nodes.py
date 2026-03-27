from langchain_core.messages import HumanMessage
from src.models import get_model
from src.state import EmailState

# Initialize the gemini model
model=get_model()

def read_email(state: EmailState):
    """Alfred reads the incoming email and logs it"""
    email=state["email"]
    print(f"Alfred is processing an email from {email['sender']}...")

    return {}   # No changes to the state needed yet

def classify_email(state: EmailState):
    """Alfred uses gemini to determine if the email is spam."""
    email=state["email"]

    prompt=f"""
    As Alfred the butler, analyze this email.
    From: {email['sender']}
    Subject: {email['subject']}
    Body: {email['body']}

    Determine if this is SPAM or LEGITIMATE.
    If it is spam, explain why briefly.
    If it is legitimate, categorize it (Inquiry, Complaint, Thank you, etc.).
    """

    messages=[HumanMessage(content=prompt)]
    response=model.invoke(messages)
    response_text=response.content.lower()

    is_spam="spam" in response_text and "not spam" not in response_text

    spam_reason=None
    if is_spam and "reason:" in response_text:
        spam_reason=response_text.split("reason:")[1].strip()

    email_category=None
    if not is_spam:
        categories=["inquiry", "complaint", "thank you", "request", "information"]
        for category in categories:
            if category in response_text:
                email_category=category
                break
    
    new_messages=state.get("messages",[])+[
        {"role":"user", "content": prompt},
        {"role":"assistant","content":response.content}
    ]

    return{
        "is_spam":is_spam,
        "spam_reason":spam_reason,
        "email_category":email_category,
        "messages":new_messages
    }

def handle_spam(state: EmailState):
    """Alfred discards spam email with a note."""
    print(f"Alfred has marked the email as spam. Reason:{state['spam_reason']}")
    print("The email has been moved to the spam folder.")

    return {}

def draft_response(state: EmailState):
    """Alfred drafts a preliminary response for legitimate emails"""
    email=state["email"]
    category=state["email_category"] or "general"

    # Prepare a prompt for the LLM
    prompt=f"""
    As Alfred the butler, draft a polite preliminary response to this email.

    Email:
    From: {email['sender']}
    Subject: {email['subject']}
    Body: {email['body']}

    This email has been categorized as: {category}

    Draft a brief, professional response that Mr. Vishal can review and personalize before sending.
    """

    # Call the LLM
    messages=[HumanMessage(content=prompt)]
    response=model.invoke(messages)

    # Update messages for tracking
    new_messages=state.get("message",[])+[
        {"role":"user","content":prompt},
        {"role":"assistant","content":response}
    ]

    # Return state updates
    return {
        "email_draft":response.content,
        "messages":new_messages
    }

def notify_mr_vishal(state: EmailState):
    """Alfred notifies Mr. Vishal about the email and presents the draft response"""
    email=state["email"]

    print("\n"+"="*50)
    print(f"Sir, you have received an email from: {email['sender']}")
    print(f"Subject: {email['subject']}")
    print(f"Category: {state['email_category']}")
    print("\nI've prepared a draft response for your review:")
    print("-"*50)
    print(state["email_draft"])
    print("="*50+"\n")

    return {}

