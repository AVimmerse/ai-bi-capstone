import streamlit as st
from config import APP_TITLE, DATA_PATH
from data_loader import load_data
from stats_store import build_stats_store
from retriever import retrieve
from chains import answer_question

st.set_page_config(page_title=APP_TITLE, layout="wide")
st.title(APP_TITLE)
st.caption("AI-powered Business Intelligence Assistant (RAG + Memory + Streamlit)")

@st.cache_data
def _load():
    df = load_data(DATA_PATH)
    store = build_stats_store(df)
    return df, store

df, store = _load()

if "chat" not in st.session_state:
    st.session_state.chat = []

with st.sidebar:
    st.subheader("Dataset")
    st.write(f"Rows: {len(df)}")
    st.write(f"Columns: {len(df.columns)}")
    st.write(df.columns.tolist())

    st.subheader("Controls")
    k = st.slider("Retriever context chunks (k)", 1, 8, 4)

query = st.text_input("Ask a BI question (eg, sales trend, top products, regional performance):")

if st.button("Ask InsightForge") and query.strip():
    chunks = retrieve(store, query, k=k)
    context = "\n\n".join([f"[{name}]\n{text}" for name, text in chunks])

    reply = answer_question(query, context, st.session_state.chat)

    st.session_state.chat.append({"user": query, "assistant": reply})

st.divider()
for turn in st.session_state.chat[::-1]:
    st.markdown(f"**User:** {turn['user']}")
    st.markdown(f"**InsightForge:** {turn['assistant']}")
    st.write("")
