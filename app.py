import pandas as pd
import requests
import streamlit as st

from database import init_db, load_history, save_results

API_URL = "http://127.0.0.1:8000/analyze"


st.set_page_config(
    page_title="Customer Feedback Analyzer",
    page_icon="📝",
    layout="centered",
)


init_db()


st.title("📝 Customer Feedback Analyzer")
st.write("Paste your customer reviews below, one review per line.")

reviews_text = st.text_area("Reviews", height=180)


if st.button("Analyze"):
    reviews = [line.strip() for line in reviews_text.splitlines() if line.strip()]

    if not reviews:
        st.warning("Please enter at least one review.")
    else:
        results = []
        with st.spinner("Analyzing reviews..."):
            for review in reviews:
                try:
                    response = requests.post(
                        API_URL,
                        json={"text": review},
                        timeout=30,
                    )
                    response.raise_for_status()
                    data = response.json()

                    
                    if isinstance(data, str):
                        st.error(f"Backend error: {data}")
                        continue

                    results.append({
                        "review": review,
                        "label": data["label"],
                        "score": data["score"],
                        "theme": data["theme"],
                    })
                except Exception as e:
                    st.error(f"Could not connect to backend: {e}")
                    break

        if results:
            save_results(results)


st.subheader("Results")
history = load_history()
df = pd.DataFrame(history, columns=["review", "label", "score", "theme"])
st.dataframe(df, use_container_width=True, hide_index=True)