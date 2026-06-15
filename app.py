import streamlit as st
from textblob import TextBlob

# Page Configuration
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="😊",
    layout="centered"
)

# Title
st.title("😊 Sentiment Analysis")
st.write("Enter a sentence to analyze its sentiment.")

# User Input
text = st.text_area(
    "Enter Text",
    placeholder="Type your sentence here..."
)

# Analyze Button
if st.button("Analyze Sentiment"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity

        if polarity > 0:
            st.success("😊 Positive Sentiment")
        elif polarity < 0:
            st.error("😞 Negative Sentiment")
        else:
            st.info("😐 Neutral Sentiment")

        st.write(f"**Polarity Score:** {polarity:.2f}")