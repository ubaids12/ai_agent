import streamlit as st
import requests

# Title
st.title("🤝 Your Personal Assistant")

# Subheader
st.subheader("What can your personal assistant do?")

st.markdown("""
1. Answer questions on various topics.   
2. Arrange Calendar events and meetings.  
3. Read your emails and send replies.
4. Manage your tasks and to-do lists.
5. Take quick notes.
6. Track expenses and budgeting.
""")

st.subheader("💬 Chat with your assistant")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input box
user_message = st.chat_input()

if user_message:
    
    # Show user msg
    with st.chat_message("user"):
        st.markdown(user_message)

    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    # Send request
    response = requests.post(
        "https://ubaidashraf.app.n8n.cloud/webhook-test/fcdd3480-e404-4900-bbdd-f7a4f5c62c45",
        json={"message": user_message}
    )

    # Debug print
    data = response.json()
    print(data)

    # Safe extraction
    if isinstance(data, list):
        ai_response = data[0].get("output", "No output found")

    elif isinstance(data, dict):
        ai_response = data.get("output", str(data))

    else:
        ai_response = "Invalid response"

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(ai_response)

    st.session_state.messages.append(
        {"role": "assistant", "content": ai_response}
    )