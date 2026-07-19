import streamlit as st
from src.generator import generate_quiz

st.set_page_config(page_title="AI Sports Quiz Generator")

st.title("🏆 AI Sports Quiz Generator")

sport = st.selectbox(
    "Select Sport",
    ["Cricket", "Football", "Basketball", "Tennis", "Hockey"]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

num_questions = st.slider(
    "Number of Questions",
    1,
    10,
    5
)

if st.button("Generate Quiz"):
    with st.spinner("Generating quiz..."):
        quiz = generate_quiz(
            sport,
            difficulty,
            num_questions
        )

    st.success("Quiz Generated Successfully!")

    st.code(quiz, language="json")