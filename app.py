
import streamlit as st
from research import research_agent

st.set_page_config(
    page_title="Research Agent",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI Research Agent")
st.write("Ask a research question. The agent searches the web and prepares an answer with sources.")

question = st.text_input(
    "Enter your research question:",
    placeholder="Example: What are the latest developments in artificial intelligence?"
)

if st.button("Research", type="primary"):
    if question.strip():

        with st.spinner("Searching the web and preparing your answer..."):
            try:
                answer, sources = research_agent(question)

                st.subheader("Research Answer")
                st.write(answer)

                st.subheader("Sources")

                for i, source in enumerate(sources, start=1):
                    st.markdown(
                        f"[{i}. {source.get('title', 'Source')}]({source.get('url', '#')})"
                    )

            except Exception as e:
                st.error(f"An error occurred: {e}")

    else:
        st.warning("Please enter a research question.")
