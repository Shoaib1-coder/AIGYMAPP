import streamlit as st
import google.generativeai as genai

#  Set your Gemini API key here
API_KEY = st.secrets["GEMINI_API_KEY"] 
genai.configure(api_key=API_KEY)

# Initialize model
model = genai.GenerativeModel("gemini-1.5-flash")

# Streamlit UI
st.set_page_config(page_title="AI Gym Coach", page_icon="💪")
st.title("💪 AI Virtual Fitness Chatbot")
st.write("Ask me anything about workouts, nutrition, and fitness!")

# User input
user_input = st.text_input("You:", "")

if st.button("Ask"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            # Add a fixed prompt so answers are always gym-related
            gym_prompt = (
                "You are a professional fitness coach. "
                "Answer ONLY gym, workout, bodybuilding, and nutrition related questions. "
                "Answer in 7 line"
                "If the question is unrelated to fitness, politely say you only answer gym questions.\n\n"
                f"User: {user_input}\nCoach:"
            )
            
            response = model.generate_content(gym_prompt)
            st.markdown(f"**Coach's Reply:** {response.text}")
    else:
        st.warning("Please enter a question.")




