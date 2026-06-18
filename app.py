import streamlit as st
import google.generativeai as genai
from database import get_chat_history
from database import clear_chat_history
from config import GEMINI_API_KEY
from tech_filter import is_tech_question
from database import create_table, save_chat

# ==================================
# GEMINI SETUP
# ==================================

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# ==================================
# DATABASE
# ==================================

create_table()

# ==================================
# PAGE CONFIG
# ==================================

st.set_page_config(
    page_title="AI Tech Support Chatbot",
    page_icon="💻",
    layout="wide"
)

# ==================================
# CUSTOM CSS
# ==================================
st.markdown("""
<style>

/* =========================
   HIDE STREAMLIT ELEMENTS
========================= */

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}

/* Keep toolbar visible */
header {
    background:#0b1220 !important;
}

[data-testid="stToolbar"]{
    display:block !important;
}

/* =========================
   GLOBAL
========================= */

html,
body,
.stApp,
[data-testid="stAppViewContainer"],
.main {
    background:#0b1220 !important;
    color:white !important;
}

/* Remove white areas */
[data-testid="stHeader"]{
    background:#0b1220 !important;
}

[data-testid="stBottomBlockContainer"]{
    background:#0b1220 !important;
}

.stChatFloatingInputContainer{
    background:#0b1220 !important;
}

/* Main Container */

.block-container{
    max-width:1400px !important;
    padding-top:0.5rem !important;
    padding-bottom:0rem !important;
}

/* =========================
   SIDEBAR
========================= */

section[data-testid="stSidebar"]{
    background:#111827 !important;
    border-right:1px solid #1f2937 !important;
}

section[data-testid="stSidebar"] *{
    color:white !important;
}

/* =========================
   TITLE
========================= */

h1{
    text-align:center;
    color:white !important;
    font-size:48px !important;
    font-weight:700 !important;
}

p{
    color:#94a3b8 !important;
}

/* =========================
   ALERT CARD
========================= */

[data-testid="stAlert"]{
    background:#16263f !important;
    border:1px solid #233554 !important;
    border-radius:16px !important;
    color:white !important;
}

/* =========================
   CHAT MESSAGE
========================= */

.stChatMessage{
    background:#16263f !important;
    border:1px solid #233554 !important;
    border-radius:16px !important;
    padding:16px !important;
}

[data-testid="stChatMessageContent"]{
    color:white !important;
    font-size:16px !important;
    line-height:1.8 !important;
}

/* =========================
   CHAT INPUT
========================= */

[data-testid="stChatInput"]{
    background:#16263f !important;
    border:1px solid #233554 !important;
    border-radius:18px !important;
    padding:6px !important;
}

/* Input Wrapper */

[data-baseweb="textarea"]{
    background:#ffffff !important;
    border-radius:12px !important;
}

/* TYPED TEXT */

textarea,
textarea:focus,
textarea:active{
    color:#000000 !important;
    background:#ffffff !important;
    -webkit-text-fill-color:#000000 !important;
    caret-color:#000000 !important;
    opacity:1 !important;
    font-size:16px !important;
}

/* Placeholder */

textarea::placeholder{
    color:#64748b !important;
}

/* Send Button */

[data-testid="stChatInput"] button{
    background:#2563eb !important;
    color:white !important;
    border:none !important;
    border-radius:12px !important;
}

/* Buttons */

.stButton button{
    width:100%;
    background:#2563eb !important;
    color:white !important;
    border:none !important;
    border-radius:12px !important;
}

/* Scrollbar */

::-webkit-scrollbar{
    width:8px;
}

::-webkit-scrollbar-thumb{
  st.markdown("### 📜 Recent Questions")

    history = get_chat_history()

    if history:

        for chat_id, question, answer in history:

            if st.button(
                question[:40] + "...",
                key=f"history_{chat_id}"
            ):

                st.session_state.selected_question = question

                st.session_state.selected_answer = answer

    else:

        st.info(
            "No previous questions found."
        )

    st.markdown("---")

if st.button(
    "🗑 Clear Chat",
    key="clear_chat_btn",
    use_container_width=True
):

    st.session_state.messages = []

    if "selected_question" in st.session_state:
        del st.session_state["selected_question"]

    if "selected_answer" in st.session_state:
        del st.session_state["selected_answer"]

    st.rerun()    background:#334155;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)
# ==================================
# SIDEBAR
# ==================================
with st.sidebar:

    st.markdown("# 🛠 Tech Support")
    st.markdown("---")

    st.markdown("### 📜 Recent Questions")

    history = get_chat_history()

    if history:

        for chat_id, question, answer in history[-10:]:

            if st.button(
                question[:35] + "...",
                key=f"history_{chat_id}",
                use_container_width=True
            ):

                st.session_state.messages = [
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": answer}
                ]

                st.rerun()

    else:
        st.info("No previous questions found.")

    st.markdown("---")

    if st.button(
        "🗑 Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()
# ==================================
# HEADER
# ==================================

st.markdown("""
<div style="text-align:center;padding-top:20px;">

<h1 style="
font-size:64px;
font-weight:800;
color:white;
">
🛠 AI Tech Support Assistant
</h1>

<p style="
font-size:22px;
color:#94a3b8;
">
Powered by Google Gemini AI
</p>

</div>
""", unsafe_allow_html=True)

# ==================================
# WELCOME MESSAGE
# ==================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) == 0:

    st.info("""
👋 Welcome to AI Tech Support Assistant


Ask any technical support question.
""")
# ==================================
# PREVIOUS CHAT DISPLAY
# ==================================

if "selected_question" in st.session_state:

    with st.expander(
        "📜 Previous Chat",
        expanded=True
    ):

        st.markdown(
            f"**Question:** {st.session_state.selected_question}"
        )

        st.markdown("---")

        st.markdown(
            st.session_state.selected_answer
        )
# ==================================
# CHAT HISTORY
# ==================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ==================================
# USER INPUT
# ==================================

user_input = st.chat_input(
    "Describe your technical issue..."
)
if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    user_lower = user_input.lower().strip()

    # ==================================
    # GREETINGS
    # ==================================
    if user_lower in ["hi", "hii", "hello", "hey"]:

     response = """
👋 Hello!

Welcome to AI Tech Support Assistant.

How can I assist you today?
"""

    elif user_lower == "good morning":

     response = """
🌅 Good Morning!

Welcome to AI Tech Support Assistant.

How can I help you today?
"""

    elif user_lower == "good afternoon":

      response = """
☀️ Good Afternoon!

Welcome to AI Tech Support Assistant.

How can I help you today?
"""

    elif user_lower == "good evening":

     response = """
🌙 Good Evening!

Welcome to AI Tech Support Assistant.

How can I help you today?
"""
    # ==================================
    # HOW ARE YOU
    # ==================================

    elif user_lower in [
        "how are you",
        "how are you?",
        "how r u",
        "how are u"
    ]:

        response = """
😊 I'm doing well, thank you for asking.

I am your AI Technical Support Assistant.

I can help with:

• Computer Problems

• Laptop Problems

• Wi-Fi Issues

• Printer Troubleshooting

• Windows Errors

• Software Installation

• Hardware Diagnostics

• Browser Issues

• Outlook & Email Problems

Please describe your technical issue and I'll guide you step-by-step.
"""

    # ==================================
    # THANKS
    # ==================================

    elif user_lower in [
        "thanks",
        "thank you",
        "thx"
    ]:

        response = """
😊 You're welcome!

I'm glad I could help.

If you need assistance with:

• Computer Issues

• Wi-Fi Problems

• Printer Troubleshooting

• Windows Errors

• Software Installation

Feel free to ask anytime.
"""

    # ==================================
    # HELP
    # ==================================

    elif user_lower in [
        "help",
        "help me",
        "what can you do",
        "what are your capabilities"
    ]:

        response = """
🛠 AI Tech Support Assistant Capabilities

I can assist with:

• Computer & Laptop Problems

• Slow System Performance

• Wi-Fi & Network Troubleshooting

• Printer Issues

• Windows Errors

• Software Installation

• Browser Problems

• Bluetooth Issues

• Outlook & Email Problems

• Hardware Diagnostics

Please describe your issue and I'll provide step-by-step troubleshooting.
"""

    # ==================================
    # NON-TECH QUESTIONS
    # ==================================

    elif not is_tech_question(user_input):

     response = """
🤖 I'm an AI Technical Support Assistant.

I can help with technical issues and troubleshooting.

Please describe your technical problem.
"""

    # ==================================
    # TECH QUESTIONS
    # ==================================

    else:

     prompt = f"""
You are an AI Technical Support Assistant.

Rules:

1. Answer only technical support questions.
2. Keep responses short and professional.
3. Use ONLY bullet points for troubleshooting steps.
4. Maximum 6 bullet points.
5. Do not use paragraphs.
6. Do not combine multiple steps into a single bullet point.
7. Every bullet point must start on a new line.
8. Ask only one follow-up question.
9. Start directly with the solution.
10. Do not write introductions such as:
   - Hello
   - Certainly
   - I'd be happy to help
   - I understand your issue

IMPORTANT:

Return your response exactly in this format:

🔍 Solution

• Step 1

• Step 2

• Step 3

• Step 4

• Step 5

❓ Follow-up Question

User Question:
{user_input}
"""

     try:

            with st.spinner("🔍 Analyzing issue..."):

                result = model.generate_content(prompt)

                response = result.text.strip()

     except Exception as e:

            response = f"Error: {str(e)}"

    save_chat(
        user_input,
        response
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)