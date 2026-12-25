import streamlit as st
from rag import search_documents
from llm import generate_answer, FALLBACK

st.set_page_config(page_title="Uni Help Desk", page_icon="🎓", layout="centered")

st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #1e3a8a, #2563eb, #06b6d4);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
.main-header h1 { color: white; margin: 0; font-size: 34px; }
.main-header p { color: #dbeafe; margin-top: 8px; }
.policy-card {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 8px;
    font-size: 14px;
}
</style>
<div class="main-header">
    <h1>🎓 University Help Desk</h1>
    <p>Ask questions about university policies. Answers come only from official rule documents.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("📚 Policy Documents")
    policies = [
        "📖 Library Rules",
        "🏠 Hostel Rules",
        "💳 Fee and Payment Policy",
        "👨‍🏫 Faculty Guidelines",
        "📝 Examination Policy",
        "✅ Attendance Policy",
    ]
    for p in policies:
        st.markdown(f'<div class="policy-card">{p}</div>', unsafe_allow_html=True)
    st.info("You can only ask questions. Documents cannot be uploaded or changed here.")

st.markdown("**Try asking:**")
col1, col2 = st.columns(2)
examples = [
    "What is the attendance requirement?",
    "What are the library timings?",
    "How can I pay my fee?",
    "What are the hostel rules?",
]
clicked = None
for i, ex in enumerate(examples):
    col = col1 if i % 2 == 0 else col2
    if col.button(ex, use_container_width=True):
        clicked = ex

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Type your question here...") or clicked

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching university rules..."):
            docs = search_documents(question)
            answer = generate_answer(question, docs, st.secrets["GROQ_API_KEY"])
            st.markdown(answer)
            if answer != FALLBACK:
                sources = sorted(set(d.metadata.get("source_file", "Unknown") for d in docs))
                st.caption("📄 Sources: " + ", ".join(sources))

    st.session_state.messages.append({"role": "assistant", "content": answer})
