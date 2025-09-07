import streamlit as st
import joblib

# Load the trained model
pipeline = joblib.load('Movie_Sentiment.joblib')

# Set up the UI
st.title("🎬 Movie Review Sentiment Analyzer")
st.write("Enter a movie review to analyze its sentiment:")

# Text input
user_input = st.text_area("Review Text:", height=150)

# Analyze button
if st.button("Analyze Sentiment"):
    if user_input.strip():
        # Make prediction
        prediction = pipeline.predict([user_input])[0]
        
        # Display result
        if prediction == 1:
            st.success("✅ Positive Sentiment")
        else:
            st.error("❌ Negative Sentiment")
    else:
        st.warning("Please enter a review to analyze.")