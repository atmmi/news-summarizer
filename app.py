import streamlit as st
from newspaper import Article
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="News Summarizer", layout="centered")

st.title("AI News Summarizer")

url = st.text_input("Enter article URL")

if st.button("Summarize"):
    if not url:
        st.warning("Please enter an article link.")
    else:
        try:
            article = Article(url)
            article.download()
            article.parse()

            title = article.title
            text = article.text

            st.subheader(title)

            prompt = f"""
            Summarize this news article clearly and professionally.
            Include:
            1. Main summary
            2. Key points
            3. Why it matters

            Article:
            {text}
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a professional news summarizer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )

            summary = response.choices[0].message.content
            st.write(summary)

        except Exception as e:
            st.error(f"Error: {e}")