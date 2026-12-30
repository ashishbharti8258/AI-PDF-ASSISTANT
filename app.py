import streamlit as st
import shutil
import textwrap
from pathlib import Path

from langchain_core.messages import HumanMessage, AIMessage

from backend.chat_memory import memory, get_chat_config

from backend.ai_agent import build_graph, ask_question

from backend.pdf_processing import (
    extract_pdf_text,
    split_documents
)

from backend.rag_pipeline import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)

from frontend.ui import (
    load_custom_css,
    render_sidebar,
    render_header,
    render_chat,
    render_welcome,
    get_user_question
)

from database.chat_history import (
    initialize_database,
    create_chat,
    get_all_chats,
    update_chat_title,
    delete_chat
)


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="AI PDF Assistant",
    page_icon="📚",
    layout="wide"
)


# ---------------------------------------
# DATABASE INITIALIZATION
# ---------------------------------------

initialize_database()

VECTORSTORE_DIR = Path("vectorstore")
VECTORSTORE_DIR.mkdir(exist_ok=True)


# ---------------------------------------
# SESSION STATE INITIALIZATION
# ---------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "active_chat_id" not in st.session_state:

    chats = get_all_chats()

    if chats:
        st.session_state.active_chat_id = chats[0][0]
    else:
        st.session_state.active_chat_id = create_chat()

if "processed_files_by_chat" not in st.session_state:
    st.session_state.processed_files_by_chat = {}


# ---------------------------------------
# CHAT VECTOR STORE FUNCTIONS
# ---------------------------------------

def get_vectorstore_path(chat_id):

    return VECTORSTORE_DIR / str(chat_id)


def load_chat_vectorstore(chat_id):

    path = get_vectorstore_path(chat_id)

    index_file = path / "index.faiss"

    metadata_file = path / "index.pkl"

    if index_file.exists() and metadata_file.exists():

        return load_vector_store(str(path))

    return None


def save_chat_vectorstore(chat_id, vector_store):

    if vector_store is not None:

        path = get_vectorstore_path(chat_id)

        save_vector_store(
            vector_store,
            str(path)
        )


# ---------------------------------------
# RESTORE CHAT MESSAGES
# ---------------------------------------

def load_chat_messages(chat_id):

    graph = build_graph(None)

    config = get_chat_config(chat_id)

    state = graph.get_state(config)

    if not state or not state.values:
        return []

    saved_messages = state.values.get("messages", [])

    restored_messages = []

    for message in saved_messages:

        if isinstance(message, HumanMessage):

            restored_messages.append({
                "role": "user",
                "content": message.content
            })

        elif isinstance(message, AIMessage):

            restored_messages.append({
                "role": "assistant",
                "content": message.content,
                "sources": message.additional_kwargs.get(
                    "sources", []
                )
            })

    return restored_messages


# ---------------------------------------
# LOAD ACTIVE CHAT DATA
# ---------------------------------------

st.session_state.vector_store = load_chat_vectorstore(
    st.session_state.active_chat_id
)

st.session_state.messages = load_chat_messages(
    st.session_state.active_chat_id
)


# ---------------------------------------
# PROCESS PDF FILES
# ---------------------------------------

def process_pdf_files(uploaded_files):

    chat_id = st.session_state.active_chat_id

    processed = st.session_state.processed_files_by_chat.setdefault(
        chat_id, set()
    )

    new_chunks = []

    successful_files = []

    for pdf_file in uploaded_files:

        signature = (
            pdf_file.name,
            len(pdf_file.getvalue())
        )

        if signature in processed:
            continue

        try:

            documents = extract_pdf_text(pdf_file)

            chunks = split_documents(documents)

            new_chunks.extend(chunks)

            successful_files.append(signature)

        except Exception as e:

            st.error(
                f"Error processing {pdf_file.name}: {e}"
            )

    if new_chunks:

        if st.session_state.vector_store is None:

            st.session_state.vector_store = create_vector_store(
                new_chunks
            )

        else:

            st.session_state.vector_store.add_documents(
                new_chunks
            )

        save_chat_vectorstore(
            chat_id,
            st.session_state.vector_store
        )

        processed.update(successful_files)

        st.success(
            f"Successfully processed {len(successful_files)} PDF file(s)."
        )

    elif not new_chunks and not successful_files:
        st.info("These PDF files have already been processed.")


# ---------------------------------------
# CHAT SIDEBAR
# ---------------------------------------

with st.sidebar:
    brand_html = """
            <div class="brand">
                <div class="brand-logo">✦</div>
                <div>
                    <div class="brand-title">DocuMind AI</div>
                    <div class="brand-subtitle">
                        Intelligent Document Platform
                    </div>
                </div>
            </div>
            """
    st.markdown(
            textwrap.dedent(brand_html).strip(),
                unsafe_allow_html=True
        )
    st.divider()

    st.subheader("💬 Chat History")

    # New Chat
    if st.button(
        "＋ New Chat",
        use_container_width=True,
        key="create_new_chat"
    ):

        new_chat_id = create_chat()

        st.session_state.active_chat_id = new_chat_id

        st.session_state.messages = []

        st.session_state.vector_store = None

        st.rerun()

    # Get existing chats
    chats = get_all_chats()

    chat_ids = [chat[0] for chat in chats]

    chat_titles = {
        chat[0]: chat[1]
        for chat in chats
    }

    # Chat selector
    if chat_ids:

        selected_chat_id = st.selectbox(
            "Previous conversations",
            options=chat_ids,
            index=chat_ids.index(
                st.session_state.active_chat_id
            ),
            format_func=lambda chat_id: chat_titles.get(
                chat_id, "Untitled Chat"
            ),
            key="chat_history_selector"
        )

        # Switch conversation
        if selected_chat_id != st.session_state.active_chat_id:

            st.session_state.active_chat_id = selected_chat_id

            st.session_state.vector_store = load_chat_vectorstore(
                selected_chat_id
            )

            st.session_state.messages = load_chat_messages(
                selected_chat_id
            )

            st.rerun()

    st.divider()

    # Delete current chat
    if st.button(
        "🗑️ Delete Current Chat",
        use_container_width=True,
        key="delete_current_chat"
    ):

        old_chat_id = st.session_state.active_chat_id

        delete_chat(old_chat_id)

        memory.delete_thread(old_chat_id)

        old_path = get_vectorstore_path(old_chat_id)

        if old_path.exists():
            shutil.rmtree(old_path)

        st.session_state.processed_files_by_chat.pop(
            old_chat_id, None
        )

        remaining_chats = get_all_chats()

        if remaining_chats:

            new_active_id = remaining_chats[0][0]

        else:

            new_active_id = create_chat()

        st.session_state.active_chat_id = new_active_id

        st.session_state.vector_store = load_chat_vectorstore(
            new_active_id
        )

        st.session_state.messages = load_chat_messages(
            new_active_id
        )

        st.rerun()


# ---------------------------------------
# LOAD FRONTEND
# ---------------------------------------

load_custom_css()

uploaded_files = render_sidebar() or []

render_header()


# ---------------------------------------
# PROCESS SIDEBAR PDF UPLOADS
# ---------------------------------------

if uploaded_files:

    with st.spinner("Processing PDF documents..."):

        process_pdf_files(uploaded_files)


# ---------------------------------------
# WELCOME MESSAGE
# ---------------------------------------
if not st.session_state.messages:
    render_welcome()


# ---------------------------------------
# DISPLAY CHAT
# ---------------------------------------

render_chat(st.session_state.messages)


# ---------------------------------------
# CHAT INPUT
# ---------------------------------------

prompt = get_user_question()

if prompt:

    question = (prompt.text or "").strip()

    attached_files = prompt.files or []

    # ---------------------------------------
    # PROCESS ATTACHED PDF FILES
    # ---------------------------------------

    if attached_files:

        with st.spinner("Processing attached PDFs..."):

            process_pdf_files(attached_files)

    # ---------------------------------------
    # GENERATE ANSWER
    # ---------------------------------------

    if question:

        # Set chat title using first question
        current_chats = get_all_chats()

        current_title = next(
            (
                title
                for chat_id, title in current_chats
                if chat_id == st.session_state.active_chat_id
            ),
            "New Chat"
        )

        if current_title == "New Chat":

            title = " ".join(question.split())[:40]

            update_chat_title(
                st.session_state.active_chat_id,
                title
            )

        # Display user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # ---------------------------------------
        # AI RESPONSE WITH OR WITHOUT PDF
        # ---------------------------------------

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    graph = build_graph(
                        st.session_state.vector_store
                    )

                    response = ask_question(
                        graph,
                        question,
                        st.session_state.active_chat_id
                    )
                    answer = response["answer"]
                    sources = response["sources"]
                    verification_status = response["verification_status"]

                    # Display answer
                    st.markdown(answer)
                    # ---------------------------------------
                    # VERIFICATION STATUS
                    # ---------------------------------------

                    if response["retrieval_used"]:

                        if verification_status == "supported":

                            st.success(
                                "✅ Answer checked against retrieved PDF passages."
                            )

                        else:

                            st.warning(
                                "⚠️ The answer could not be verified against the PDF."
                            )

                    else:

                        st.caption(
                            "💬 General conversation — PDF verification not required."
                        )

                    # Retrieval status
                    if response["retrieval_used"]:

                        st.caption("📄 PDF retrieval was used.")

                        with st.expander("View rewritten search query"):
                            st.code(response["search_query"])

                    else:

                        st.caption("💬 Answered without PDF retrieval.")

                    # Display sources
                    if sources:

                        with st.expander("📄 View Sources"):

                            for source in sources:

                                st.write(
                                    f"**File:** {source['file']} "
                                    f"| **Page:** {source['page']}"
                                )

                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(
                        f"Error generating answer: {str(e)}"
                    )