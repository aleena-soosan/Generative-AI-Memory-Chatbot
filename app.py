import streamlit as st
from io import BytesIO
from pypdf import PdfReader

from rag.text_chunker import split_text
from rag.vector_store import store_document_chunks

from database.db import (
    create_tables,
    create_conversation,
    get_conversations,
    get_messages,
    delete_conversation
)

from chatbot_engine import generate_chat_response


# Page configuration
st.set_page_config(
    page_title="AI Memory Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Initialize SQLite tables
create_tables()

st.title("🤖 Generative AI Memory Chatbot")
st.caption("Multi-Chat Memory | SQLite | ChromaDB | RAG")


# Initialize active conversation
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None


# Sidebar
with st.sidebar:

    st.header("💬 Conversations")

    # Create a new conversation
    if st.button("➕ New Chat", use_container_width=True):

        new_id = create_conversation("New Conversation")

        st.session_state.conversation_id = new_id

        st.rerun()

    st.divider()

    # Display previous conversations
    conversations = get_conversations()

    for conversation in conversations:

        conversation_id = conversation[0]
        title = conversation[1]

        col1, col2 = st.columns([4, 1])

        with col1:

            if st.button(
                f"💬 {title} ({conversation_id})",
                key=f"chat_{conversation_id}",
                use_container_width=True
            ):
                st.session_state.conversation_id = conversation_id
                st.rerun()

        with col2:

            if st.button(
                "🗑️",
                key=f"delete_{conversation_id}"
            ):
                delete_conversation(conversation_id)

                if st.session_state.conversation_id == conversation_id:
                    st.session_state.conversation_id = None

                st.rerun()
    st.divider()

    st.header("📄 Document Upload")

    uploaded_file = st.file_uploader(
        "Upload a PDF or TXT file",
        type=["pdf", "txt"],
        accept_multiple_files=False
    )

    if uploaded_file is not None:

        if st.button("📥 Process Document"):

            try:
                # Limit uploads to 10 MB
                file_bytes = uploaded_file.getvalue()

                if len(file_bytes) > 10 * 1024 * 1024:
                    st.error("File exceeds the 10 MB limit.")

                else:
                    # Extract document text
                    if uploaded_file.name.lower().endswith(".pdf"):

                        reader = PdfReader(BytesIO(file_bytes))

                        text = "\n".join(
                            page.extract_text() or ""
                            for page in reader.pages
                        )

                    else:
                        text = file_bytes.decode("utf-8")

                    if not text.strip():
                        st.warning(
                            "No readable text found in the document."
                        )

                    else:
                        # Split document into chunks
                        chunks = split_text(
                            text,
                            chunk_size=500,
                            overlap=100
                        )

                        # Generate embeddings and store chunks
                        with st.spinner("Processing document..."):

                            saved_count = store_document_chunks(
                                chunks,
                                uploaded_file.name
                            )

                        st.success(
                            f"Document processed! "
                            f"{saved_count} new chunks stored."
                        )

            except UnicodeDecodeError:
                st.error(
                    "Unable to read the TXT file. "
                    "Please upload a UTF-8 encoded text file."
                )

            except Exception as e:
                st.error(f"Document processing failed: {e}")

# Main chat area
conversation_id = st.session_state.conversation_id

if conversation_id is None:

    st.info("Click 'New Chat' to start a conversation.")

else:

    # Display saved conversation history
    messages = get_messages(conversation_id)

    for role, content in messages:

        with st.chat_message(role):
            st.write(content)

    # Chat input
    user_input = st.chat_input("Type your message here...")

    if user_input:

        # Display user message
        with st.chat_message("user"):
            st.write(user_input)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = generate_chat_response(
                    conversation_id,
                    user_input
                )

                st.write(response)

        st.rerun()
        from io import BytesIO
from pypdf import PdfReader

from rag.text_chunker import split_text
from rag.vector_store import store_document_chunks