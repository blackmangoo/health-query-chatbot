import streamlit as st
import sys
import os
import time

# Ensure src is in the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chatbot import get_initial_messages, get_chat_response
from src.safety import append_disclaimer

# ==========================================
# Premium UI Configuration (Dark Ocean/Glass Theme)
# ==========================================
st.set_page_config(
    page_title="Aura Health AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a stunning, premium dynamic design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap');

    /* Global Typography & Background */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at top left, #0b192c, #000000);
        color: #e2e8f0;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        color: #ffffff;
    }

    /* Premium Top Title / Banner */
    .premium-title {
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 3rem;
        margin-bottom: 0px;
        text-align: center;
        letter-spacing: -1px;
    }
    
    .title-subtitle {
        text-align: center;
        color: #94a3b8;
        font-weight: 400;
        margin-top: -10px;
        margin-bottom: 30px;
        font-size: 1.1rem;
    }

    /* Safety Disclaimer Banner */
    .emergency-banner {
        background: rgba(255, 59, 48, 0.1);
        border: 1px solid rgba(255, 59, 48, 0.3);
        border-radius: 12px;
        padding: 16px 20px;
        color: #ff453a;
        font-weight: 500;
        margin-bottom: 25px;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(255, 59, 48, 0.05);
        display: flex;
        align-items: center;
        gap: 10px;
        transition: transform 0.3s ease;
    }
    .emergency-banner:hover {
        transform: translateY(-2px);
    }

    /* Chat Bubbles (Glassmorphism) */
    .stChatMessage {
        border-radius: 16px !important;
        padding: 15px 20px !important;
        margin-bottom: 15px;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        animation: fadeIn 0.4s ease-out;
    }
    
    /* User Message Bubble */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: linear-gradient(145deg, rgba(79, 172, 254, 0.1), rgba(0, 242, 254, 0.05)) !important;
        border: 1px solid rgba(0, 242, 254, 0.2);
        box-shadow: 0 4px 15px rgba(0, 242, 254, 0.05);
        border-bottom-right-radius: 4px !important;
    }
    
    /* Assistant Message Bubble */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: rgba(30, 41, 59, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        border-bottom-left-radius: 4px !important;
    }
    
    /* Chat Avatars */
    .stChatMessage .st-emotion-cache-1c7y2kd {
        background-color: transparent !important;
        font-size: 1.5rem;
    }

    /* Sidebar Glassmorphism */
    [data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.7);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 12px 24px;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        text-transform: uppercase;
        font-size: 0.85rem;
        box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(79, 172, 254, 0.4);
        color: white;
    }
    .stButton>button:active {
        transform: translateY(1px);
    }
    
    /* Chat Input Area */
    .stChatInputContainer {
        border-radius: 16px;
        background: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(79, 172, 254, 0.3) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        padding: 5px;
        backdrop-filter: blur(10px);
    }
    .stChatInputContainer:focus-within {
        border-color: #00f2fe !important;
        box-shadow: 0 0 0 1px #00f2fe, 0 8px 32px rgba(0, 242, 254, 0.2) !important;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Hide specific Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ==========================================
# Sidebar
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #00f2fe;'>✨ Aura Health</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 0.9rem;'>Next-Gen Clinical AI</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 🧬 Architecture")
    st.markdown(
        """
        - **Engine:** Llama 3 (70B) via Groq
        - **Latency:** ~300ms Inference
        - **Safety:** Multi-layer Keyword Routing
        - **Interface:** React/Streamlit Glass
        """
    )
    st.markdown("---")
    
    if st.button("🔄 Reset Session", use_container_width=True):
        st.session_state.messages = get_initial_messages()
        st.rerun()

# ==========================================
# Main App Structure
# ==========================================

# Premium Header
st.markdown("<h1 class='premium-title'>Aura Health AI</h1>", unsafe_allow_html=True)
st.markdown("<p class='title-subtitle'>Advanced general health, nutrition, and fitness insights at lightspeed.</p>", unsafe_allow_html=True)

st.markdown("""
<div class="emergency-banner">
    <div style="font-size: 1.5rem;">⚕️</div>
    <div>
        <b>CLINICAL DISCLAIMER:</b> This AI serves informational purposes only. It is not licensed to diagnose, treat, or prevent any medical condition. For emergencies, contact local health authorities immediately.
    </div>
</div>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = get_initial_messages()

# Display chat messages (skip the first system prompt)
for msg in st.session_state.messages:
    if msg["role"] != "system":
        avatar = "👤" if msg["role"] == "user" else "✨"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

# ==========================================
# Chat Input & AI Response
# ==========================================
if prompt := st.chat_input("E.g., What is the neurobiology of sleep, and how does caffeine affect it?"):
    
    # 1. Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # 2. Get and display assistant response
    with st.chat_message("assistant", avatar="✨"):
        response_placeholder = st.empty()
        full_response = ""
        
        # Stream the response chunk by chunk
        for chunk in get_chat_response(st.session_state.messages):
            full_response += chunk
            response_placeholder.markdown(full_response + "▌")
            
        # 3. Append medical disclaimer if it's not an emergency block
        if "🚨 **EMERGENCY DETECTED** 🚨" not in full_response:
            full_response = append_disclaimer(full_response)
            
        # Final render without the cursor
        response_placeholder.markdown(full_response)
        
    # Add assistant message to state
    st.session_state.messages.append({"role": "assistant", "content": full_response})
