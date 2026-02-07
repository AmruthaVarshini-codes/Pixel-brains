import streamlit as st
from groq import Groq
import random
import tempfile
from PIL import Image, ImageDraw
import pyttsx3
import time

GROQ_API_KEY = "my API"

client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="Pixel Brains", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")

if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

if st.session_state.dark_mode:
    css = """
    body { background-color: #2E2E2E; color: #FFFFFF; font-family: 'Inter', sans-serif; line-height: 1.6; }
    .stApp { background-color: #2E2E2E; }
    .stButton>button { background-color: #4CAF50; color: white; border-radius: 8px; border: none; padding: 12px 24px; font-weight: 500; transition: all 0.3s; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    .stButton>button:hover { background-color: #45a049; transform: translateY(-2px); }
    h1 { color: #FFFFFF; font-size: 48px; font-weight: 700; text-align: center; margin-bottom: 20px; }
    h2, h3 { color: #FFFFFF; font-size: 32px; font-weight: 600; text-align: center; margin-bottom: 15px; }
    .stTextInput, .stTextArea { background-color: #555; color: #FFFFFF; border-radius: 8px; border: 1px solid #4CAF50; padding: 10px; }
    .stSelectbox, .stRadio { background-color: #555; color: #FFFFFF; border-radius: 8px; border: 1px solid #4CAF50; }
    .stSidebar { background-color: #333; border-right: 1px solid #4CAF50; padding: 20px; }
    .stProgress > div > div > div { background-color: #4CAF50; }
    .card { background-color: #555; color: #FFFFFF; padding: 25px; border-radius: 12px; margin: 15px 0; box-shadow: 0 4px 12px rgba(0,0,0,0.5); border: 1px solid #4CAF50; text-align: center; }
    .flashcard { background-color: #4CAF50; color: white; padding: 25px; border-radius: 12px; text-align: center; font-size: 1.3em; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    .fade-in { animation: fadeIn 0.5s ease-in; }
    """
else:
    css = """
    body { background-color: #F5F5F5; color: #333333; font-family: 'Inter', sans-serif; line-height: 1.6; }
    .stApp { background-color: #F5F5F5; }
    .stButton>button { background-color: #4CAF50; color: white; border-radius: 8px; border: none; padding: 12px 24px; font-weight: 500; transition: all 0.3s; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    .stButton>button:hover { background-color: #45a049; transform: translateY(-2px); }
    h1 { color: #333333; font-size: 48px; font-weight: 700; text-align: center; margin-bottom: 20px; }
    h2, h3 { color: #333333; font-size: 32px; font-weight: 600; text-align: center; margin-bottom: 15px; }
    .stTextInput, .stTextArea { background-color: #FFFFFF; color: #333333; border-radius: 8px; border: 1px solid #E0E0E0; padding: 10px; }
    .stSelectbox, .stRadio { background-color: #FFFFFF; color: #333333; border-radius: 8px; border: 1px solid #E0E0E0; }
    .stSidebar { background-color: #FFFFFF; border-right: 1px solid #E0E0E0; padding: 20px; }
    .stProgress > div > div > div { background-color: #4CAF50; }
    .card { background-color: #FFFFFF; color: #333333; padding: 25px; border-radius: 12px; margin: 15px 0; box-shadow: 0 4px 12px rgba(0,0,0,0.1); border: 1px solid #E0E0E0; text-align: center; }
    .flashcard { background-color: #4CAF50; color: white; padding: 25px; border-radius: 12px; text-align: center; font-size: 1.3em; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    .fade-in { animation: fadeIn 0.5s ease-in; }
    """

st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'mode' not in st.session_state:
    st.session_state.mode = "Learning Mode"
if 'progress' not in st.session_state:
    st.session_state.progress = 0
if 'flashcard_flipped' not in st.session_state:
    st.session_state.flashcard_flipped = False
if 'current_flashcard' not in st.session_state:
    st.session_state.current_flashcard = {"term": "Supervised Learning", "definition": "Learning with labeled data"}
if 'xp' not in st.session_state:
    st.session_state.xp = 0
if 'streak' not in st.session_state:
    st.session_state.streak = 0
if 'badges' not in st.session_state:
    st.session_state.badges = []
if 'skill_level' not in st.session_state:
    st.session_state.skill_level = "Beginner"
if 'voice_enabled' not in st.session_state:
    st.session_state.voice_enabled = False
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""
if 'start_time' not in st.session_state:
    st.session_state.start_time = time.time()

st.sidebar.title("🧠 Pixel Brains")
st.sidebar.markdown("**Your AI-Powered ML Learning Hub!**")
page = st.sidebar.radio("Navigate", [
    "🏠 Home", "📖 Text Explanations", "💻 Code Generators", 
    "📚 Flashcards", "🎥 Video Representations", 
    "❓ Quiz", "📚 Learn Concept"
], key="page")

if page == "🏠 Home":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("Welcome to Pixel Brains! 🚀")
    st.markdown("**Learn ML like a pro—beginner-friendly, fun, and AI-powered.**")
    
    if st.button("Toggle Dark Mode"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()
    
    if not st.session_state.logged_in:
        st.subheader("Login to Track Progress")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username and password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.start_time = time.time()
                st.success(f"Logged in as {username}!")
                st.rerun()
            else:
                st.error("Please enter username and password.")
    else:
        st.subheader(f"Welcome back, {st.session_state.username}!")
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()
        
        with st.expander("🚀 New Here? Quick Tutorial"):
            st.write("1. **Ask Questions**: Use 📖 Text Explanations to get AI answers.")
            st.write("2. **Generate Code**: Try 💻 Code Generators for ML snippets.")
            st.write("3. **Play & Learn**: Take ❓ Quizzes to reinforce knowledge.")
            st.write("4. **Track Progress**: Check your achievements!")
        
        st.subheader("Daily Challenge")
        challenge = "Explain 'Neural Networks' in Lazy Mode and earn 20 XP!"
        st.write(challenge)
        if st.button("Complete Challenge"):
            st.session_state.xp += 20
            st.session_state.streak += 1
            st.success("Challenge completed! +20 XP, Streak: {} days".format(st.session_state.streak))
            st.balloons()
        
        elapsed_time = time.time() - st.session_state.start_time
        hours, remainder = divmod(int(elapsed_time), 3600)
        minutes, seconds = divmod(remainder, 60)
        timer_str = f"{hours:02}:{minutes:02}:{seconds:02}"
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown("<div class='card'><h3>XP Points</h3><p>{}</p></div>".format(st.session_state.xp), unsafe_allow_html=True)
        with col2:
            st.markdown("<div class='card'><h3>Streak</h3><p>{} days</p></div>".format(st.session_state.streak), unsafe_allow_html=True)
        with col3:
            st.markdown("<div class='card'><h3>Progress</h3><p>{}%</p></div>".format(int(st.session_state.progress * 100)), unsafe_allow_html=True)
        with col4:
            st.markdown("<div class='card'><h3>Session Timer</h3><p>{}</p></div>".format(timer_str), unsafe_allow_html=True)
        
        st.progress(st.session_state.progress)
        st.subheader("Daily ML Fact")
        st.write("Machine Learning can predict stock prices using historical data!")
        st.subheader("Tips & Tricks")
        with st.expander("Expand for Tips"):
            st.write("- Switch to Lazy Mode for quick summaries.")
        
        st.subheader("Quick Start Guide")
        st.write("📖 **Text Explanations**: Ask 'What is overfitting?' and click 'Explain!'")
        st.write("💻 **Code Generators**: Enter 'linear regression' and generate code.")
        
        if st.button("Start Learning!"):
            st.session_state.page = "📚 Learn Concept"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "📖 Text Explanations":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("Text Explanations 📖")
    st.write("Get AI-powered explanations for ML topics!")
    mode = st.session_state.mode
    skill = st.session_state.skill_level
    question = st.text_input("Ask a question:")
    st.help("Enter a question like 'What is ML?'")
    
    st.session_state.voice_enabled = st.checkbox("Enable Voice (Hear Explanation)")
    
    if st.button("Explain!"):
        try:
            prompt = f"Explain {question} simply for {skill} level." if mode == "Learning Mode" else f"Give a quick 1-sentence summary of {question}."
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.1-8b-instant"
            )
            explanation = response.choices[0].message.content
            st.success("Here's your explanation:")
            st.write(explanation)
            st.session_state.progress += 0.1
            st.session_state.xp += 10
            
            if st.session_state.voice_enabled:
                engine = pyttsx3.init()
                engine.say(explanation)
                engine.runAndWait()
        except Exception as e:
            st.error(f"Oops! Check your API key. Error: {e}")
    
    if st.button("Regenerate Explanation"):
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "💻 Code Generators":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("Code Generators 💻")
    st.write("Generate beginner-friendly ML code!")
    topic = st.text_input("Enter topic:")
    if st.button("Generate Code!"):
        try:
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": f"Generate simple Python code for {topic} in ML, with comments."}],
                model="llama-3.1-8b-instant"
            )
            st.code(response.choices[0].message.content, language="python")
            st.session_state.progress += 0.1
            st.session_state.xp += 10
        except Exception as e:
            st.error(f"Oops! Error: {e}")
    
    if st.button("Regenerate Code"):
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "📚 Flashcards":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("ML Flashcards 📚")
    st.write("Learn ML terms with interactive flashcards!")
    if st.button("Generate New Flashcard"):
        try:
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": "Generate a random ML term and its simple definition for beginners."}],
                model="llama-3.1-8b-instant"
            )
            content = response.choices[0].message.content
            if ":" in content:
                term, definition = content.split(":", 1)
                st.session_state.current_flashcard = {"term": term.strip(), "definition": definition.strip()}
                st.session_state.flashcard_flipped = False
        except Exception as e:
            st.error(f"Flashcard error: {e}")
    
    if st.session_state.current_flashcard:
        if not st.session_state.flashcard_flipped:
            st.markdown(f"<div class='flashcard'>{st.session_state.current_flashcard['term']}</div>", unsafe_allow_html=True)
            if st.button("Flip Card"):
                st.session_state.flashcard_flipped = True
                st.rerun()
        else:
            st.markdown(f"<div class='flashcard'>{st.session_state.current_flashcard['definition']}</div>", unsafe_allow_html=True)
            if st.button("Next Card"):
                st.session_state.flashcard_flipped = False
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "🎥 Video Representations":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("Video Representations 🎥")
    st.write("Watch ML tutorials and visualizations!")
    st.write("Embedded ML Tutorial:")
    st.video("https://www.youtube.com/watch?v=ukzFI9rgwfU", format="video/mp4")
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "❓ Quiz":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("ML Quiz ❓")
    st.write("Test your knowledge with AI-generated quizzes!")
    quiz_type = st.selectbox("Choose Quiz Type", ["Multiple Choice", "True/False", "Topic-Specific"])
    if quiz_type == "Topic-Specific":
        topic = st.text_input("Enter a topic (e.g., Neural Networks):")
        prompt = f"Generate 3 multiple-choice ML questions on {topic} for {st.session_state.skill_level} level, with answers."
    elif quiz_type == "True/False":
        prompt = f"Generate 3 true/false ML questions for {st.session_state.skill_level} level, with answers."
    else:
        prompt = f"Generate 3 multiple-choice ML questions for {st.session_state.skill_level} level, with answers."
    
    if st.button("Start Quiz"):
        try:
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.1-8b-instant"
            )
            st.write(response.choices[0].message.content)
            score = st.slider("Your Score (0-10)", 0, 10)
            st.session_state.quiz_score = score
            if score >= 7:
                st.session_state.xp += 15
                st.success("Great job! 🎉 +15 XP")
        except Exception as e:
            st.error(f"Quiz error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "📚 Learn Concept":
    st.markdown("<div class='fade-in'>", unsafe_allow_html=True)
    st.title("Learn Concept 📚")
    st.write("Dive into a key ML concept with AI guidance!")
    concept = st.selectbox("Choose a Concept", ["Supervised Learning", "Neural Networks", "Overfitting", "Regression"])
    if st.button("Learn!"):
        try:
            prompt = f"Explain {concept} in simple terms for beginners, with examples."
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.1-8b-instant"
            )
            st.success(f"Here's your lesson on {concept}:")
            st.write(response.choices[0].message.content)
            st.session_state.progress += 0.1
            st.session_state.xp += 10
        except Exception as e:
            st.error(f"Oops! Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("*Made with ❤️ for ML learners.*")