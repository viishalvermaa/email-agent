import streamlit as st
import os
from dotenv import load_dotenv
from langfuse.langchain import CallbackHandler
from src.graph import create_graph

# Configuration
load_dotenv()
st.set_page_config(page_title="Alfred: Email Butler")

# Initialize Graph and Tracing
app=create_graph()
langfuse_handler=CallbackHandler()

# Streamlit UI
st.title("Alfred Email Butler")
st.subheader("Automated Email Processing with LangGraph & Gemini")

with st.form("email_form"):
    sender=st.text_input("Sender Email", placeholder="john.doe@example.com")
    subject=st.text_input("Subject")
    body=st.text_area("Email Body")
    submit=st.form_submit_button("Process Email")

if submit:
    if not sender or not subject or not body:
        st.error("Please fill in all the fields.")
    else:
        with st.spinner("Alfred is analyzing..."):
            # Initial State
            initial_state={
                "email":{
                    "sender":sender,
                    "subject":subject,
                    "body":body
                },
                "is_spam":None,
                "spam_reason":None,
                "email_category":None,
                "email_draft":None,
                "messages":[]
            }

            # Execute Graph with Langfuse Tracing
            result=app.invoke(
                initial_state,
                config={"callbacks":[langfuse_handler]}
            )

            # Display Results
            st.divider()
            if result.get("is_spam"):
                st.warning("This email was marked as SPAM.")
                st.info(f"**Reason:** {result.get('spam_reason')}")
            else:
                st.success("Email is Legitimate")
                st.write(f"**Category:** {result.get('email_category','General')}")

                st.subheader("Draft Response")
                st.text_area("Alfred's Suggestion:", value=result.get("email_draft"), height=200)

            st.toast("Trace sent to Langfuse")
