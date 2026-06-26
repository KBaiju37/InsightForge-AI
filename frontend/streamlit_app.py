import streamlit as st
import requests

st.set_page_config(
    page_title="InsightForge AI",
    page_icon="🔥",
    layout="wide"
)

if "uploaded" not in st.session_state:
    st.session_state.uploaded = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:

    st.title("🔥 InsightForge AI")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        if st.button("Upload"):

            with st.spinner("Creating embeddings..."):

                response = requests.post(
                    "http://127.0.0.1:8000/upload",
                    files={
                        "file": (
                            uploaded_pdf.name,
                            uploaded_pdf.getvalue(),
                            "application/pdf"
                        )
                    }
                )

            if response.status_code == 200:

                st.success("PDF Uploaded!")

                st.session_state.uploaded = True

                st.session_state.messages = []

                st.rerun()

    st.divider()

    if st.button("Clear Chat"):

        st.session_state.messages = []

        st.rerun()

# Main page

st.title("🔥 InsightForge AI")

st.caption("AI Powered PDF Question Answering")

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.write(msg["content"])

if st.session_state.uploaded:

    prompt = st.chat_input("Ask anything about your PDF...")

    if prompt:

        st.session_state.messages.append(
            {
                "role":"user",
                "content":prompt
            }
        )

        with st.chat_message("user"):

            st.write(prompt)

        with st.spinner("Thinking..."):

            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={
                    "question":prompt
                }
            )

        answer = response.json()["answer"]

        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer
            }
        )

        with st.chat_message("assistant"):

            st.write(answer)

else:

    st.info("⬅ Upload a PDF from the sidebar to start chatting.")