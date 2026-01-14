import streamlit as st

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="ChatUI",
    page_icon="💬",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------------- CSS Styling ----------------
st.markdown("""
<style>
html, body, [class*="css"] {
    background-color: #fff7f9 !important;
    color: #1f2937 !important;
}

.main {
    background-color: #fff7f9;
}

h1 {
    text-align: center;
    color: #c0266d;
    font-weight: 700;
}

.stChatMessage {
    background-color: #ffffff;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 10px;
    border: 1px solid #f3c4d8;
}

.stChatMessage[data-testid="chat-message-user"] {
    background-color: #ffe4ec;
    color: #4a044e;
}

.stChatMessage[data-testid="chat-message-assistant"] {
    background-color: #ffffff;
    color: #111827;
}

.stChatInput textarea {
    background-color: #ffffff !important;
    color: #111827 !important;
    border-radius: 16px;
    border: 1px solid #f3c4d8;
    padding: 10px;
}

.stSidebar {
    background-color: #fff0f5 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Title ----------------
st.markdown("<h1>ChatUI</h1>", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
st.sidebar.title("File Upload")
uploaded_file = st.sidebar.file_uploader(
    "Browse a file",
    type=["txt", "pdf", "csv", "png", "jpg"]
)

if uploaded_file:
    st.sidebar.success(f"Uploaded: {uploaded_file.name}")

# ---------------- Chat History Init ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []   # ✅ FIXED

# ---------------- Display Chat ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------------- Chat Input ----------------
user_input = st.chat_input("Type your message…")

if user_input:
    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    with st.chat_message("user"):
        st.write(user_input)

    # Assistant reply
    if uploaded_file:
        reply = f"📁 **{uploaded_file.name}** uploaded.\n\n💬 You said: {user_input}"
    else:
        reply = f"💬 You said: {user_input}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })
    with st.chat_message("assistant"):
        st.write(reply)
