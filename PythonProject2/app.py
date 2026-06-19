import streamlit as st
from research_agent import research_topic
from summary_agent import summarize
from report_agent import generate_pdf

st.title("Multi-Agent AI Research System")

topic = st.text_input("Enter Research Topic")

if st.button("Generate Report"):

    with st.spinner("Researching..."):
        research = research_topic(topic)

    with st.spinner("Summarizing..."):
        summary = summarize(research)

    st.subheader("Summary")
    st.write(summary)

    pdf_file = generate_pdf(topic, summary)

    st.success("PDF Generated Successfully!")

    with open(pdf_file, "rb") as f:
        st.download_button(
            "Download PDF",
            f,
            file_name=pdf_file
        )