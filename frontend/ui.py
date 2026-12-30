import html
import streamlit as st


# ==========================================
# BRANDING
# ==========================================

def render_brand():
    brand_html = (
        '<div class="brand">'
        '<div class="brand-logo">✦</div>'
        "<div>"
        '<div class="brand-title">DocuMind AI</div>'
        '<div class="brand-subtitle">Intelligent Document Platform</div>'
        "</div>"
        "</div>"
    )
    st.markdown(brand_html, unsafe_allow_html=True)


# ==========================================
# CUSTOM CSS
# ==========================================

def load_custom_css():
    css = """
<style>
.stApp {
    background:
        radial-gradient(circle at 82% 0%, rgba(99, 102, 241, 0.14), transparent 34%),
        radial-gradient(circle at 12% 18%, rgba(139, 92, 246, 0.08), transparent 28%),
        #090D18;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1080px;
    padding-top: 1.75rem;
    padding-bottom: 6.5rem;
}

html, body, [class*="css"] {
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

/* Branding */
.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
}

.brand-logo {
    width: 42px;
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    font-size: 21px;
    background: linear-gradient(135deg, #6366F1, #8B5CF6);
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.28);
    flex-shrink: 0;
}

.brand-title {
    font-size: 18px;
    font-weight: 750;
    color: #F8FAFC;
    letter-spacing: -0.02em;
}

.brand-subtitle {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 2px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0C1220;
    border-right: 1px solid rgba(148, 163, 184, 0.12);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

/* Buttons */
.stButton > button {
    border-radius: 11px;
    border: 1px solid rgba(129, 140, 248, 0.25);
    background: rgba(99, 102, 241, 0.12);
    color: #E0E7FF;
    font-weight: 600;
    min-height: 40px;
    transition: all 0.18s ease;
}

.stButton > button:hover {
    background: rgba(99, 102, 241, 0.24);
    border-color: #818CF8;
    color: #FFFFFF;
    transform: translateY(-1px);
}

/* Inputs & Uploader */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #141C2E !important;
    border-radius: 10px;
    color: #F8FAFC !important;
}

[data-testid="stFileUploader"] {
    background: rgba(30, 41, 59, 0.45);
    border: 1px dashed rgba(129, 140, 248, 0.38);
    border-radius: 13px;
    padding: 10px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

/* Header */
.dashboard-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    border: 1px solid rgba(129, 140, 248, 0.28);
    background: rgba(99, 102, 241, 0.10);
    color: #C7D2FE;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    margin-bottom: 12px;
}

.dashboard-title {
    font-size: clamp(30px, 3.8vw, 42px);
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -0.03em;
    color: #F8FAFC;
    margin-bottom: 10px;
}

.dashboard-title span {
    background: linear-gradient(90deg, #818CF8, #C084FC);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.dashboard-subtitle {
    color: #94A3B8;
    font-size: 15px;
    line-height: 1.6;
    max-width: 620px;
}

/* Feature cards */
.feature-card {
    background: rgba(17, 24, 39, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 14px;
    padding: 18px 18px 16px 18px;
    height: 100%;
    transition: border-color 0.18s ease, transform 0.18s ease, background 0.18s ease;
}

.feature-card:hover {
    border-color: rgba(129, 140, 248, 0.45);
    background: rgba(23, 32, 52, 0.90);
    transform: translateY(-2px);
}

.feature-icon {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
    background: rgba(99, 102, 241, 0.14);
    border: 1px solid rgba(129, 140, 248, 0.22);
    margin-bottom: 12px;
}

.feature-title {
    font-size: 15px;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.feature-description {
    font-size: 13px;
    line-height: 1.55;
    color: #94A3B8;
}

/* Getting started callout */
.getting-started {
    margin-top: 16px;
    margin-bottom: 24px;
    padding: 14px 18px;
    border-radius: 12px;
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-left: 3px solid #818CF8;
}

.getting-title {
    font-size: 13px;
    font-weight: 700;
    color: #E0E7FF;
    margin-bottom: 6px;
}

.getting-text {
    font-size: 13px;
    line-height: 1.75;
    color: #94A3B8;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.12);
    border-radius: 14px;
    padding: 12px 16px;
    margin-bottom: 10px;
    gap: 12px;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: rgba(99, 102, 241, 0.10);
    border-color: rgba(129, 140, 248, 0.24);
}

[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {
    width: 30px !important;
    height: 30px !important;
    border-radius: 9px !important;
    font-size: 14px !important;
}

[data-testid="stChatMessageContent"] p {
    margin-bottom: 0.35rem;
    font-size: 14.5px;
    line-height: 1.6;
    color: #E2E8F0;
}

[data-testid="stChatMessageContent"] p:last-child {
    margin-bottom: 0;
}

[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottom"] > div > div {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] {
    width: 100% !important;
    max-width: 1080px !important;
    margin: 0 auto !important;
    background: linear-gradient(
        180deg,
        rgba(20, 28, 46, 0.96),
        rgba(13, 19, 34, 0.98)
    ) !important;
    border: 1px solid rgba(129, 140, 248, 0.30) !important;
    border-radius: 16px !important;
    padding: 4px 8px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45) !important;
}

[data-testid="stChatInput"]:focus-within {
    border-color: rgba(139, 92, 246, 0.75) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.16), 0 12px 32px rgba(0, 0, 0, 0.55) !important;
}

/* Keep internal Streamlit wrappers full-width */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] [data-baseweb="textarea"] {
    width: 100% !important;
    max-width: 100% !important;
    flex: 1 1 auto !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] textarea {
    width: 100% !important;
    min-height: 42px !important;
    background: transparent !important;
    color: #F8FAFC !important;
    font-size: 14.5px !important;
    line-height: 1.5 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #7C8AA1 !important;
    white-space: nowrap;
}

/* Expanders & Dividers */
[data-testid="stExpander"] {
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 12px;
    background: rgba(15, 23, 42, 0.5);
}

hr {
    border-color: rgba(148, 163, 184, 0.12);
    margin: 1.1rem 0;
}

.stCaption {
    color: #94A3B8;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #090D18;
}

::-webkit-scrollbar-thumb {
    background: #374151;
    border-radius: 10px;
}

/* Responsive */
@media (max-width: 768px) {
    .dashboard-title {
        font-size: 30px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================
# ==========================================
# SIDEBAR
# ==========================================

def render_sidebar():
    with st.sidebar:
       
        # 2. Action buttons (New conversation / Delete Current Chat)
        if st.session_state.get("messages"):
            if st.button("✨ New conversation", use_container_width=True, key="new_chat_btn"):
                st.session_state.messages = []
                st.rerun()

        # Keep your existing "Delete Current Chat" button right here if it lives in ui.py/app.py

        st.divider()

        # 3. Document library
        st.markdown("##### 📂 DOCUMENT LIBRARY")
        uploaded_files = st.file_uploader(
            "Upload your PDF documents",
            type=["pdf"],
            accept_multiple_files=True,
            key="sidebar_pdf_uploader",
            help="Upload one or multiple PDF documents.",
        )

        # ... rest of sidebar unchanged ...
        return uploaded_files


# ==========================================
# MAIN HEADER
# ==========================================

def render_header():
    # No render_brand() here since it now sits at the top of the sidebar
    header_html = (
        '<div class="dashboard-eyebrow">✦ INTELLIGENT DOCUMENT WORKSPACE</div>'
        '<div class="dashboard-title">'
        "Your documents.<br>"
        "<span>One intelligent conversation.</span>"
        "</div>"
        '<div class="dashboard-subtitle">'
        "Upload your PDF documents and ask questions "
        "using your AI-powered document assistant."
        "</div>"
    )
    st.markdown(header_html, unsafe_allow_html=True)
    st.divider()

# ==========================================
# MAIN HEADER
# ==========================================

def render_header():
    header_html = (
        '<div class="dashboard-eyebrow">✦ INTELLIGENT DOCUMENT WORKSPACE</div>'
        '<div class="dashboard-title">'
        "Your documents.<br>"
        "<span>One intelligent conversation.</span>"
        "</div>"
        '<div class="dashboard-subtitle">'
        "Upload your PDF documents and ask questions "
        "using your AI-powered document assistant."
        "</div>"
    )
    st.markdown(header_html, unsafe_allow_html=True)
    st.divider()


# ==========================================
# WELCOME DASHBOARD
# ==========================================

def render_welcome():
    features = [
        ("📄", "Document summaries", "Concise overviews of long PDFs."),
        ("🔍", "Smart search", "Pinpoint passages across files."),
        ("🧠", "Deep explanations", "Clear breakdowns of dense topics."),
    ]
    cols = st.columns(3, gap="small")

    for col, (icon, title, desc) in zip(cols, features):
        with col:
            card_html = (
                '<div class="feature-card">'
                f'<div class="feature-icon">{html.escape(icon)}</div>'
                f'<div class="feature-title">{html.escape(title)}</div>'
                f'<div class="feature-description">{html.escape(desc)}</div>'
                "</div>"
            )
            st.markdown(card_html, unsafe_allow_html=True)

    getting_started_html = (
        '<div class="getting-started">'
        '<div class="getting-title">💡 Getting started</div>'
        '<div class="getting-text">'
        "1. Upload one or more PDFs from the sidebar.<br>"
        "2. Ask a question in the chat bar below.<br>"
        "3. Inspect cited pages and verification status on answers."
        "</div>"
        "</div>"
    )
    st.markdown(getting_started_html, unsafe_allow_html=True)


# ==========================================
# CHAT RENDERING
# ==========================================

def render_chat(messages):
    for message in messages:
        role = message["role"]
        avatar = "👤" if role == "user" else ":material/auto_awesome:"

        with st.chat_message(role, avatar=avatar):
            st.markdown(message["content"])

            if role == "assistant":
                sources = message.get("sources", [])

                if sources:
                    with st.expander("📄 View document sources"):
                        for source in sources:
                            source_name = html.escape(
                                str(source.get("file", "Unknown"))
                            )
                            page = html.escape(
                                str(source.get("page", "Unknown"))
                            )
                            st.markdown(f"**📁 {source_name}**")
                            st.caption(f"Page {page}")
                            st.divider()

                verification_status = message.get("verification_status")
                retrieval_used = message.get("retrieval_used", True)

                if verification_status == "supported":
                    st.caption("✅ Answer checked against PDF evidence.")
                elif verification_status == "unsupported":
                    st.caption("⚠️ Supporting evidence could not be established.")
                elif verification_status == "verification_error":
                    st.caption("⚠️ Verification could not be completed.")
                elif not retrieval_used:
                    st.caption(
                        "💬 General conversation · Answered without PDF retrieval."
                    )


# ==========================================
# FOOTER
# ==========================================

def render_footer():
    st.divider()

    footer_html = (
        '<div style="text-align:center; color:#8995AA; font-size:12px; '
        'padding:12px; line-height:1.9;">'
        '<strong style="color:#C7D2FE;">✦ DocuMind AI</strong><br>'
        "Intelligent Document Platform<br>"
        "Powered by Gemini · LangGraph · FAISS"
        "</div>"
    )
    st.markdown(footer_html, unsafe_allow_html=True)


# ==========================================
# CHAT INPUT
# ==========================================

def get_user_question():
    return st.chat_input(
        "Ask anything about your documents...",
        accept_file="multiple",
        file_type=["pdf"],
        max_upload_size=50,
        key="chat_input",
    )