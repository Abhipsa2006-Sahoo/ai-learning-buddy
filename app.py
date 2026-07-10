import streamlit as st
import google.generativeai as genai
if "history" not in st.session_state:
    st.session_state.history = []
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(
    page_title="AI Learning Buddy Pro",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>

.main{
    background-color:#F8FAFC;
}

h1{
    color:#2563EB;
    text-align:center;
}

.stButton>button{
    background:#2563EB;
    color:white;
    border-radius:10px;
    height:50px;
    width:180px;
    font-size:18px;
}

</style>
""",unsafe_allow_html=True)
st.markdown("""
# 🎓 AI Learning Buddy Pro

### Learn Smarter with Google Gemini AI
""")
with st.sidebar:

    st.title("📚 Learning Assistant")

    st.info("""
Welcome!

Choose a topic.

Select an activity.

Click Generate.

Happy Learning!
""")
topic = st.text_input("Enter a Topic")
option = st.selectbox(
    "Choose Activity",
    [
"Explain Concept",
"Real-Life Example",
"Generate Quiz",
"Interview Questions",
"Summary",
"Important Points",
"Ask Anything"
]
)
difficulty = st.selectbox(
    "Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)
language = st.selectbox(
    "Language",
    [
        "English",
        "Hindi"
    ]
)
if st.button("Generate"):
    if topic == "":
        st.warning("Please enter a topic.")
    else:
        if option == "Explain Concept":
            prompt = f"""
You are an expert teacher.

Explain {topic} for a {difficulty} student.

Language: {language}

Use

• headings

• bullet points

• examples

• applications

End with three key takeaways.
"""
        elif option == "Real-Life Example":
            prompt = f"""
You are an experienced teacher.

Give 3 easy-to-understand real-life examples of "{topic}".

For each example include:
• Situation
• How it relates to the topic
• Why it helps in understanding the concept

Explain everything in simple language suitable for students.
"""
        elif option == "Generate Quiz":
            prompt = f"""
You are an expert quiz creator.

Generate a quiz on "{topic}" containing exactly 5 multiple-choice questions.

For each question provide:
• Question
• Four options (A, B, C, D)
• Correct answer
• Short explanation of why the answer is correct

At the end, provide the student's total score if all answers are correct.
"""
        elif option == "Summary":
          prompt = f"""
Summarize "{topic}" in less than 200 words.

Include:
• Main idea
• Important points
• Conclusion
"""
        elif option == "Important Points":
          prompt = f"""
List the 10 most important points about "{topic}".

Explain each point in one or two lines.
"""
        elif option == "Interview Questions":
          prompt = f"""
Generate the top 10 interview questions on "{topic}".

For each question:
• Provide the answer
• Explain it briefly
• Mention the difficulty level (Easy/Medium/Hard)
"""
        else:
            prompt = f"""
You are an AI Learning Buddy.

Answer the following question about "{topic}".

Your response should:
• Be accurate
• Be easy to understand
• Include examples if applicable
• Use headings and bullet points
• End with a short summary
"""

        with st.spinner("🤖 Gemini is generating..."):
          response = model.generate_content(prompt)
        st.success("Generated Successfully ✅")
        st.write(response.text)
        st.session_state.history.append(response.text)
        st.metric("Words",len(response.text.split()))
        st.download_button("📥 Download Notes",response.text,"Notes.txt")
        st.markdown("---")
        st.subheader("📜 Previous Responses")
        for item in st.session_state.history:
          st.write(item)
        st.caption("Developed by Abhipsa Sahoo ❤️")
