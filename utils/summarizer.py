import altair as alt
import pandas as pd
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_charts(df: pd.DataFrame):
    charts = []
    for col in df.select_dtypes(include="number").columns:
        chart = alt.Chart(df).mark_bar().encode(
            x=alt.X(col, bin=True),
            y="count()"
        ).properties(title=f"Distribution of {col}")
        charts.append(chart)
    return charts

def summarize_data(df: pd.DataFrame):
    # Simple heuristic: mean, median, trend
    stats_summary = {}
    for col in df.select_dtypes(include="number").columns:
        stats_summary[col] = {
            "mean": df[col].mean(),
            "median": df[col].median(),
            "min": df[col].min(),
            "max": df[col].max()
        }
 
    # Step 2: Convert stats into a prompt for GPT
    prompt = f"""
    You are an AI data analyst. Summarize the following dataset statistics in clear,
    concise business language. Highlight key trends, risks, or opportunities.

    Statistics: {stats_summary}

    Format: 3–5 bullet points with insights.
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",   # lighter model, fast & affordable
            messages=[{"role": "system", "content": "You are a helpful AI data analyst."},
                      {"role": "user", "content": prompt}],
            max_tokens=250,
            temperature=0.5
        )

        ai_summary = response["choices"][0]["message"]["content"]

    except Exception as e:
        ai_summary = f"(LLM summary unavailable, error: {e})"

    return {
        "stats": stats_summary,
        "narrative": ai_summary
    }
