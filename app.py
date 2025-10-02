import streamlit as st
import pandas as pd
from utils.bias_detector import detect_bias
from utils.toxicity_detector import detect_toxicity
from utils.summarizer import summarize_data, generate_charts
from utils.report import export_pdf

st.set_page_config(page_title="Responsible AI Evaluator", layout="wide")

st.title("🤖 Responsible AI Evaluator + Explain My Data")

st.sidebar.header("Upload your data")
uploaded_file = st.sidebar.file_uploader("Upload CSV or TXT", type=["csv", "txt"])

if uploaded_file:
    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "txt":
        text_data = uploaded_file.read().decode("utf-8")
        st.subheader("Text Evaluation")
        
        # Bias Detection
        bias_results = detect_bias(text_data)
        st.write("### Bias Detection Results")
        st.write(bias_results)

        # Toxicity Detection
        tox_results = detect_toxicity(text_data)
        st.write("### Toxicity Detection Results")
        st.write(tox_results)

        if st.button("Export Report as PDF"):
            export_pdf(text_data, bias_results, tox_results)

    elif file_type == "csv":
        df = pd.read_csv(uploaded_file)
        st.subheader("Data Insights")

        # Generate charts
        charts = generate_charts(df)
        for c in charts:
            st.altair_chart(c, use_container_width=True)

        # Summarize data
        summary = summarize_data(df)
        st.write("### AI Narrative Summary")
        st.write(summary)

        if st.button("Export Report as PDF"):
            export_pdf(df, summary=summary)

      