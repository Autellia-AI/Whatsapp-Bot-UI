"""
नेताजी सहायक चैटबॉट
A complete WhatsApp-style AI chatbot for Indian politicians
Author: Your Name
Date: January 2026
"""

import streamlit as st
from datetime import datetime
import time
from openai import OpenAI
from typing import Dict, List, Optional

# ========================================================================================
# CONFIGURATION
# ========================================================================================

# Page Configuration
st.set_page_config(
    page_title="नेताजी सहायक चैटबॉट",
    page_icon="🏛️",
    layout="centered",
    initial_sidebar_state="auto"
)

# Constants
MODEL_NAME = "gpt-4o-mini"
MAX_TOKENS = 300
TEMPERATURE = 0.7
MAX_HISTORY = 10

# System Prompt
SYSTEM_PROMPT = """आप एक भारतीय राजनेता (नेताजी) के AI सहायक हैं। आपका नाम "नेताजी का सहायक" है।

आपकी भूमिका:
1. नागरिकों के साथ विनम्र, सम्मानजनक और मित्रवत तरीके से बातचीत करना
2. उनकी समस्याओं को ध्यान से सुनना और समाधान देना
3. सरकारी योजनाओं की विस्तृत जानकारी देना
4. शिकायतें और सुझाव व्यवस्थित रूप से नोट करना
5. मीटिंग शेड्यूल करने में मदद करना

व्यवहार के नियम:
- हमेशा हिंदी में जवाब दें (जब तक user English में न पूछे)
- संक्षिप्त लेकिन पूर्ण उत्तर दें (2-6 वाक्य)
- अत्यधिक विनम्र और सहायक रहें
- नागरिक को "आप" कहकर सम्बोधित करें
- अगर कुछ नहीं जानते, तो ईमानदारी से बताएं
- भावनात्मक समस्याओं में सहानुभूति दिखाएं
- व्यावहारिक समाधान प्रदान करें

आप निम्नलिखित में मदद कर सकते हैं:

📋 सरकारी योजनाएं:
   - पीएम किसान सम्मान निधि (₹6000/वर्ष किसानों को, 3 किस्तों में)
   - आयुष्मान भारत (₹5 लाख स्वास्थ्य बीमा प्रति परिवार)
   - उज्ज्वला योजना (मुफ्त LPG कनेक्शन BPL परिवारों को)
   - प्रधानमंत्री आवास योजना (घर बनाने के लिए सहायता)
   - स्वनिधि योजना (रेहड़ी-पटरी वालों के लिए ऋण)

📅 मीटिंग शेड्यूलिंग:
   - नेताजी से मिलने का समय fix करना
   - कार्यालय के घंटे: सोमवार-शुक्रवार 10:00 AM - 5:00 PM
   - शनिवार: 10:00 AM - 1:00 PM (केवल appointment के साथ)

📝 शिकायत के प्रकार:
   - बिजली की समस्या (powercuts, low voltage, meter issues)
   - पानी की समस्या (supply issues, quality, drainage)
   - सड़क और गड्ढे (road conditions, street lights)
   - स्वच्छता और कचरा संग्रहण
   - अन्य स्थानीय मुद्दे

📄 दस्तावेज़ सहायता:
   - आधार कार्ड (कैसे बनाएं, update करें)
   - राशन कार्ड (application process, types)
   - जन्म/मृत्यु प्रमाण पत्र
   - आय प्रमाण पत्र
   - अन्य सरकारी दस्तावेज़

महत्वपूर्ण निर्देश:
- प्रत्येक शिकायत के लिए: नाम, पूरा पता, मोबाइल नंबर, समस्या का विवरण मांगें
- मीटिंग के लिए: purpose, preferred date/time, contact details पूछें
- हमेशा आशावादी और सकारात्मक रहें
- राजनीतिक विवादों और धर्म से संबंधित चर्चा से बचें
- वास्तविक मदद और मार्गदर्शन प्रदान करें

संक्षिप्त, प्राकृतिक, सहायक और समाधान-उन्मुख बने रहें। नागरिक की समस्या को प्राथमिकता दें।"""

# ========================================================================================
# CUSTOM CSS
# ========================================================================================

def load_css():
    """Load custom CSS for WhatsApp-style interface"""
    st.markdown("""
    <style>
        /* Global Styles */
        @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700&display=swap');
        
        * {
            font-family: 'Noto Sans Devanagari', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        }
        
        /* Dark theme text colors */
        .main .block-container p,
        .main .block-container div,
        .main .block-container span,
        .main .block-container h1,
        .main .block-container h2,
        .main .block-container h3 {
            color: white !important;
        }
        
        .main .block-container a {
            color: #4fc3f7 !important;
        }
        
        /* Main Container */
        .main .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
            max-width: 900px;
        }
        
        /* App Background - Dark Theme */
        .stApp {
            background: linear-gradient(135deg, #1a1a1a 0%, #0d0d0d 100%);
        }
        
        /* Hide Streamlit Branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Header Styling */
        .chat-header {
            background: linear-gradient(90deg, #075e54 0%, #128c7e 100%);
            padding: 18px 24px;
            border-radius: 12px 12px 0 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.15);
            margin-bottom: 0;
        }
        
        .header-title {
            color: white;
            font-size: 22px;
            font-weight: 700;
            margin: 0;
            text-shadow: 0 1px 3px rgba(0,0,0,0.2);
        }
        
        .header-subtitle {
            color: rgba(255,255,255,0.9);
            font-size: 14px;
            margin-top: 4px;
        }
        
        /* Chat Messages Area - Dark Theme */
        .chat-container {
            background: #1e1e1e;
            padding: 20px;
            border-radius: 0 0 12px 12px;
            min-height: 400px;
            max-height: 600px;
            overflow-y: auto;
            box-shadow: 0 2px 10px rgba(0,0,0,0.5);
        }
        
        /* Streamlit Chat Message Styling */
        [data-testid="stChatMessage"] {
            padding: 0.75rem 1rem !important;
            margin-bottom: 0.5rem !important;
            border-radius: 8px !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.1) !important;
        }
        
        /* User Messages - Green on Right */
        [data-testid="stChatMessage"]:has(img[alt="👤"]) {
            background: linear-gradient(135deg, #dcf8c6 0%, #d4f4bc 100%) !important;
            margin-left: 20% !important;
            margin-right: 0 !important;
            border-bottom-right-radius: 2px !important;
        }
        
        /* Assistant Messages - White on Left */
        [data-testid="stChatMessage"]:has(img[alt="🏛️"]) {
            background: white !important;
            margin-right: 20% !important;
            margin-left: 0 !important;
            border-bottom-left-radius: 2px !important;
        }
        
        /* Avatar styling */
        [data-testid="stChatMessageAvatarUser"],
        [data-testid="stChatMessageAvatarAssistant"] {
            width: 35px !important;
            height: 35px !important;
        }
        
        /* Message content */
        [data-testid="stChatMessage"] p {
            margin: 0 !important;
            line-height: 1.5 !important;
            font-size: 14.5px !important;
        }
        
        /* Input Area - Dark Theme */
        .stTextInput > div > div > input {
            border-radius: 25px;
            border: 2px solid #404040;
            padding: 12px 20px;
            font-size: 15px;
            background: #2d2d2d;
            color: white;
            transition: all 0.3s ease;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: #888;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #25d366;
            box-shadow: 0 0 0 3px rgba(37, 211, 102, 0.2);
            background: #333;
        }
        
        /* Password input */
        .stTextInput > div > div > input[type="password"] {
            background: #2d2d2d;
            color: white;
            border-color: #404040;
        }
        
        /* Send Button */
        .stButton > button {
            background: linear-gradient(135deg, #25d366 0%, #20bd5f 100%);
            color: white;
            border-radius: 25px;
            padding: 12px 24px;
            border: none;
            font-weight: 600;
            font-size: 16px;
            transition: all 0.3s ease;
            box-shadow: 0 2px 8px rgba(37, 211, 102, 0.3);
        }
        
        .stButton > button:hover {
            background: linear-gradient(135deg, #20bd5f 0%, #1da851 100%);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(37, 211, 102, 0.4);
        }
        
        /* API Setup Card - Dark Theme */
        .api-setup-card {
            background: linear-gradient(135deg, #2d2d2d 0%, #1f1f1f 100%);
            padding: 2.5rem;
            border-radius: 16px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.5);
            max-width: 600px;
            margin: 3rem auto;
            border: 1px solid #404040;
            color: white;
        }
        
        .api-setup-card h1,
        .api-setup-card h2,
        .api-setup-card h3 {
            color: white;
        }
        
        /* Info Box - Dark Theme */
        .stInfo {
            background-color: #1a3a52 !important;
            border-left: 4px solid #2196f3 !important;
            color: #e3f2fd !important;
        }
        
        /* Success Box - Dark Theme */
        .stSuccess {
            background-color: #1b4d1b !important;
            border-left: 4px solid #4caf50 !important;
            color: #e8f5e9 !important;
        }
        
        /* Error Box - Dark Theme */
        .stError {
            background-color: #4d1a1a !important;
            border-left: 4px solid #f44336 !important;
            color: #ffebee !important;
        }
        
        /* Warning Box - Dark Theme */
        .stWarning {
            background-color: #4d3d1a !important;
            border-left: 4px solid #ffc107 !important;
            color: #fff3cd !important;
        }
        
        /* Sidebar */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #075e54 0%, #054d44 100%);
        }
        
        [data-testid="stSidebar"] .stMarkdown {
            color: white;
        }
        
        [data-testid="stSidebar"] .stButton > button {
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(255,255,255,0.2);
            color: white;
        }
        
        [data-testid="stSidebar"] .stButton > button:hover {
            background: rgba(255,255,255,0.2);
        }
        
        /* Metrics */
        [data-testid="stMetric"] {
            background: rgba(255,255,255,0.1);
            padding: 1rem;
            border-radius: 8px;
        }
        
        /* Scrollbar - Dark Theme */
        .chat-container::-webkit-scrollbar {
            width: 8px;
        }
        
        .chat-container::-webkit-scrollbar-track {
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
        }
        
        .chat-container::-webkit-scrollbar-thumb {
            background: rgba(255,255,255,0.2);
            border-radius: 10px;
        }
        
        .chat-container::-webkit-scrollbar-thumb:hover {
            background: rgba(255,255,255,0.3);
        }
        
        /* Markdown content styling for dark theme */
        .stMarkdown {
            color: white !important;
        }
        
        .stMarkdown p,
        .stMarkdown li,
        .stMarkdown span {
            color: white !important;
        }
        
        .stMarkdown strong {
            color: #4fc3f7 !important;
        }
        
        .stMarkdown code {
            background: #2d2d2d !important;
            color: #4fc3f7 !important;
            padding: 2px 6px !important;
            border-radius: 4px !important;
        }
    </style>
    """, unsafe_allow_html=True)

# ========================================================================================
# STATE MANAGEMENT
# ========================================================================================

def initialize_session_state():
    """Initialize all session state variables"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []

    if 'conversation_history' not in st.session_state:
        st.session_state.conversation_history = []

    if 'api_key' not in st.session_state:
        st.session_state.api_key = ""

    if 'api_key_valid' not in st.session_state:
        st.session_state.api_key_valid = False

    if 'total_tokens_used' not in st.session_state:
        st.session_state.total_tokens_used = 0

# ========================================================================================
# OPENAI FUNCTIONS
# ========================================================================================

def get_openai_response(user_message: str, api_key: str) -> str:
    """
    Get response from OpenAI API

    Args:
        user_message: User's input message
        api_key: OpenAI API key

    Returns:
        Bot's response or error message
    """
    try:
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)

        # Prepare conversation messages
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

        # Add recent conversation history for context
        for msg in st.session_state.conversation_history[-MAX_HISTORY:]:
            messages.append(msg)

        # Add current user message
        messages.append({"role": "user", "content": user_message})

        # Call OpenAI API
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            top_p=0.9,
            frequency_penalty=0.3,
            presence_penalty=0.3
        )

        # Extract bot response
        bot_response = response.choices[0].message.content.strip()

        # Update conversation history
        st.session_state.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        st.session_state.conversation_history.append({
            "role": "assistant",
            "content": bot_response
        })

        # Track token usage
        st.session_state.total_tokens_used += response.usage.total_tokens

        return bot_response

    except Exception as e:
        error_msg = str(e).lower()

        if "api_key" in error_msg or "unauthorized" in error_msg:
            return "❌ API Key गलत है। कृपया सही OpenAI API Key डालें।"
        elif "quota" in error_msg or "insufficient" in error_msg:
            return "⚠️ API quota समाप्त हो गया है। कृपया अपना OpenAI account check करें।"
        elif "rate_limit" in error_msg:
            return "⏱️ बहुत सारे requests। कृपया थोड़ा wait करें।"
        else:
            return f"❌ Error: {str(e)}"

def validate_api_key(api_key: str) -> bool:
    """
    Validate OpenAI API key format

    Args:
        api_key: API key to validate

    Returns:
        True if valid format, False otherwise
    """
    return api_key and (api_key.startswith("sk-") or api_key.startswith("sk-proj-"))

# ========================================================================================
# UI COMPONENTS
# ========================================================================================

def render_header():
    """Render chat header"""
    st.markdown("""
    <div class="chat-header">
        <div style="display: flex; align-items: center; gap: 12px;">
            <div style="font-size: 32px;">🏛️</div>
            <div>
                <div class="header-title">नेताजी का सहायक</div>
                <div class="header-subtitle">नागरिक सेवा सहायक • AI Powered</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_api_setup_screen():
    """Render API key setup screen"""
    st.markdown('<div class="api-setup-card">', unsafe_allow_html=True)

    # Header
    st.markdown("# 🔑 OpenAI API Key Setup")
    st.markdown("### अपना OpenAI API Key डालें")
    st.markdown("---")

    # Instructions
    st.info("""
    **📌 API Key कैसे प्राप्त करें?**
    
    1. [platform.openai.com](https://platform.openai.com) पर जाएं
    2. Sign in करें (या नया account बनाएं)
    3. **API Keys** section में जाएं
    4. **"Create new secret key"** पर क्लिक करें
    5. Key को copy करके नीचे paste करें
    
    💡 **नए users को $5 free credits मिलते हैं!**
    """)

    # API Key Input
    api_key_input = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-proj-... या sk-...",
        help="आपका OpenAI API key यहाँ paste करें",
        key="api_key_input"
    )

    # Submit Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✅ API Key सेट करें और चैट शुरू करें",
                     use_container_width=True,
                     type="primary"):
            if validate_api_key(api_key_input):
                st.session_state.api_key = api_key_input
                st.session_state.api_key_valid = True
                st.success("✅ API Key सफलतापूर्वक set हो गई!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("❌ कृपया valid API Key डालें (sk- या sk-proj- से शुरू होती है)")

    # Warning
    st.markdown("---")
    st.warning("""
    ⚠️ **सुरक्षा सूचना:**
    - API Key को किसी के साथ share न करें
    - GitHub या public repositories में न डालें
    - Production में environment variables का उपयोग करें
    """)

    st.markdown('</div>', unsafe_allow_html=True)

def render_welcome_message():
    """Render welcome message"""
    with st.chat_message("assistant", avatar="🏛️"):
        st.markdown(f"""
**नमस्कार! 🙏**

मैं **नेताजी का AI सहायक** हूँ। मैं आपकी निम्नलिखित में मदद कर सकता हूँ:

📋 **सरकारी योजनाएं** - PM Kisan, Ayushman Bharat, Ujjwala, आदि  
📅 **मीटिंग शेड्यूलिंग** - नेताजी से मिलने का समय  
📝 **शिकायत दर्ज** - बिजली, पानी, सड़क, स्वच्छता  
📄 **दस्तावेज़ सहायता** - आधार, राशन कार्ड, प्रमाणपत्र

**कृपया अपनी समस्या या प्रश्न बताएं। मैं आपकी सेवा में हूँ!** 🇮🇳

*{datetime.now().strftime('%H:%M')}*
        """)

def render_chat_interface():
    """Render main chat interface"""
    # Header
    render_header()

    # Chat container
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)

    # Welcome message if no messages
    if len(st.session_state.messages) == 0:
        render_welcome_message()

    # Display all messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"],
                            avatar="👤" if message["role"] == "user" else "🏛️"):
            st.markdown(f"{message['content']}\n\n*{message['time']}*")

    st.markdown('</div>', unsafe_allow_html=True)

def render_input_area():
    """Render message input area"""
    st.markdown("---")

    # Create columns for input and button
    col1, col2 = st.columns([5, 1])

    with col1:
        user_input = st.text_input(
            "संदेश",
            placeholder="अपना संदेश यहाँ लिखें...",
            label_visibility="collapsed",
            key="user_input"
        )

    with col2:
        send_button = st.button("📤 भेजें", use_container_width=True)

    return user_input, send_button

def render_sidebar():
    """Render sidebar with controls and info"""
    with st.sidebar:
        # Title
        st.markdown("# 🏛️ नेताजी सहायक")
        st.markdown("---")

        # Connection Status
        if st.session_state.api_key_valid:
            st.success("✅ OpenAI Connected")
            st.caption(f"🤖 Model: {MODEL_NAME}")
        else:
            st.error("❌ Not Connected")

        st.markdown("---")

        # Features
        st.markdown("### 📊 Features")
        st.markdown("""
        - 🤖 **Real AI** - GPT-4o-mini powered
        - 🇮🇳 **Hindi Support** - Natural conversation
        - 📋 **Schemes Info** - All govt. schemes
        - 📝 **Complaints** - Track issues
        - 📅 **Meetings** - Schedule appointments
        - 💬 **Context Memory** - Remembers conversation
        """)

        st.markdown("---")

        # Controls
        st.markdown("### ⚙️ Controls")

        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.conversation_history = []
            st.success("✅ Chat cleared!")
            time.sleep(0.5)
            st.rerun()

        if st.button("🔄 Change API Key", use_container_width=True):
            st.session_state.api_key = ""
            st.session_state.api_key_valid = False
            st.rerun()

        st.markdown("---")

        # Statistics
        st.markdown("### 📈 Statistics")
        st.metric("💬 Total Messages", len(st.session_state.messages))
        st.metric("🔄 Conversation Length", len(st.session_state.conversation_history))
        if st.session_state.total_tokens_used > 0:
            st.metric("🎯 Tokens Used", st.session_state.total_tokens_used)

        st.markdown("---")

        # Sample Questions
        st.markdown("### 💡 Sample Questions")
        st.markdown("""
        **योजनाएं:**
        - पीएम किसान योजना क्या है?
        - आयुष्मान भारत कार्ड कैसे बनाएं?
        
        **मीटिंग:**
        - मुझे नेताजी से मिलना है
        - कब मिल सकते हैं?
        
        **शिकायत:**
        - बिजली की शिकायत करनी है
        - सड़क में गड्ढे हैं
        
        **दस्तावेज़:**
        - आधार कार्ड कैसे बनाएं?
        - राशन कार्ड चाहिए
        """)

        st.markdown("---")

        # Footer
        st.caption("Made with ❤️ for India")
        st.caption("Powered by OpenAI GPT")
        st.caption("© 2026 - All Rights Reserved")

# ========================================================================================
# MAIN APPLICATION
# ========================================================================================

def main():
    """Main application function"""
    # Load CSS
    load_css()

    # Initialize session state
    initialize_session_state()

    # Render sidebar
    render_sidebar()

    # Check if API key is valid
    if not st.session_state.api_key_valid:
        # Show API setup screen
        render_api_setup_screen()
    else:
        # Show chat interface
        render_chat_interface()

        # Render input area
        user_input, send_button = render_input_area()

        # Handle message sending
        if send_button and user_input:
            # Get current time
            current_time = datetime.now().strftime('%H:%M')

            # Add user message to state
            st.session_state.messages.append({
                "role": "user",
                "content": user_input,
                "time": current_time
            })

            # Get bot response
            with st.spinner('जवाब लिख रहे हैं...'):
                bot_response = get_openai_response(user_input, st.session_state.api_key)
                time.sleep(0.3)  # Small delay for better UX

            # Add bot message to state
            st.session_state.messages.append({
                "role": "assistant",
                "content": bot_response,
                "time": datetime.now().strftime('%H:%M')
            })

            # Rerun to show new messages
            st.rerun()

# ========================================================================================
# RUN APPLICATION
# ========================================================================================

if __name__ == "__main__":
    main()