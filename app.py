import streamlit as st
from council import run_council
from chairman import stream_chairman
from observability import Timer

st.set_page_config(page_title="LLM Council", layout="wide")

st.title("🧠 LLM Council")
st.caption("Multi-model reasoning with judgment, not averaging.")

query = st.text_area("Enter your question")

if st.button("Run Council") and query:
    with st.spinner("Council deliberating..."):
        with Timer():
            docs = run_council(query)

    st.subheader("Chairman Decision (Live)")
    output_box = st.empty()

    streamed = ""
    for token in stream_chairman(docs):
        streamed += token
        output_box.markdown(streamed)
