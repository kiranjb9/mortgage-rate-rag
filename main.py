import streamlit as st
from rag_pipeline import generate_answers, process_urls

st.title("Mortgage Rate RAG System")

url1 = st.sidebar.text_input("Enter URL 1")
url2 = st.sidebar.text_input("Enter URL 2")
url3 = st.sidebar.text_input("Enter URL 3")

placeholder = st.empty()
urls = []

process_url_button = st.sidebar.button("Process URLs")
if process_url_button:
    urls = [url for url in [url1, url2, url3] if url!=""]
    if len(urls) == 0:
        st.sidebar.error("Please enter at least one URL.")
    else:
        for status in process_urls(urls):
            placeholder.text(status)

query = placeholder.text_input("Enter your query here:")
if query:
    try:
        answer, docs = generate_answers(query)
        st.subheader("Answer:")
        st.write(answer)

        sources = list(set(doc.metadata.get("source", "") for doc in docs))

        if sources:
            st.subheader("Sources:")
            for src in sources:
                st.write(src)
    
    except RuntimeError as e:
        st.error("You must process urls first")