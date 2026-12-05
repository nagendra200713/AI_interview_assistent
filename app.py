import streamlit as st
from groq import Groq

st.set_page_config(page_title = "Ai_Interview_Assistent")
st.title("AI INTERVIEW ASSISTENT")
st.caption("Created by Mohammed Askar A")

role = st.selectbox("Job role💼",["Python developer","Java developer","Data Analyst","Full stack developer"])

level =st.selectbox("Level📈",["Beginner","Intermediate","Advanced"])

with st.sidebar.expander("YOUR PROFILE",expanded=False):
  st.write("Name : Mohammed Askar A")
  st.write("Age : 19")
  st.write("Collage:")
  st.write("Sethu institute of technology")
  st.write("Year : 3rd year")
  st.write("Intro : ")
  st.write("""Hello my name is Mohammed Askar A.
  I am currently pursuing B.Tech AI&DS at sethu institue of technology.""")

with st.sidebar.expander("📋Project_Description", expanded=False):
  st.write("Title:")
  st.write(" AI_INTERVIEW ASSISTANT")
  st.write("Explanation:")
  st.write("""AI Interview Assistant is an intelligent,
  real-time copilot designed to help candidates prepare 
  for and excel in technical and behavioral interviews.
  It analyzes interview questions on the fly, suggests
  structured talking points, and provides instant feedback 
  on communication clarity and problem-solving approach.""")


key = st.secrets["Groq_Api_Key"]
Client = Groq(api_key = key)

prompt = level + "Generate 5 interview questions for the role of " + role

models = st.sidebar.radio("AI MODELS",
                          ["OPEN AI",
                           "QWEN AI"])
Model = {
  "OPEN AI":"openai/gpt-oss-120b",
  "QWEN AI":"qwen/qwen3.8-27b"
}

if st.button("Generate Responce"):
  with st.spinner("Loading..⌛"):    
    response = Client.chat.completions.create(
    model = Model[models],
    messages = [{"role" : "system",
                 "content" : "You are a 10 year experianced technical interviewer"},
                {"role" : "user","content" : prompt}],
    temperature=0.7)
    output = response.choices[0].message.content
    st.write(output)
  
