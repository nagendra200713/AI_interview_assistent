
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Mohammed Askar A")

role = st.selectbox(
    "Job role💼",
    ["Python developer", "Java developer",
     "Data Analyst", "Full stack developer"]
)

level = st.selectbox(
    "Level📈",
    ["Beginner", "Intermediate", "Advanced"]
)

with st.sidebar.expander("YOUR PROFILE", expanded=False):
    st.write("Name: Mohammed Askar A")
    st.write("Age: 19")
    st.write("College: Sethu Institute of Technology")
    st.write("Year: 3rd year")
    st.write("Intro:")
    st.write("""Hello my name is Mohammed Askar A.
    I am currently pursuing B.Tech AI&DS
    at Sethu Institute of Technology.""")

with st.sidebar.expander("📋 Project Description", expanded=False):
    st.write("Title: AI INTERVIEW ASSISTANT")
    st.write("""AI Interview Assistant is an intelligent
    copilot designed to help candidates prepare
    for technical and behavioral interviews.""")

# API KEY
key = st.secrets["Groq_Api_Key"]
Client = Groq(api_key=key)

# MODEL SELECTION
models = st.sidebar.radio(
    "AI MODELS",
    ["OPEN AI", "QWEN AI"]
)

model = {
    "OPEN AI": "openai/gpt-oss-120b",
    "QWEN AI": "qwen/qwen3-32b"
}

selected_model = model[models]

# PROMPT
prompt = f"""
Generate 5 interview questions for the role of {role}.
Difficulty level: {level}.

Provide questions with clear numbering.
"""

# GENERATE
if st.button("Generate Response"):

    try:
        with st.spinner("Loading...⌛"):

            response = Client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

            st.success("Questions Generated Successfully!")
            st.write(output)

    except Exception as e:
        st.error(f"API Error: {e}")
