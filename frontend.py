# if you dont use pipenv uncomment the following:
# from dotenv import load_dotenv
# load_dotenv()

#Step1: Setup Enhanced UI with streamlit
import streamlit as st
import requests

# Page configuration - MUST be first Streamlit command
st.set_page_config(
    page_title="AI Agent Hub", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .sidebar .sidebar-content {
        background-color: #e8e8e8;
    }
    .stTextArea > div > div > textarea {
        background-color: white;
        border-radius: 10px;
    }
    .stSelectbox > div > div {
        background-color: white;
        border-radius: 10px;
    }
    .stRadio > div {
        background-color: white;
        border-radius: 10px;
        padding: 10px;
    }
    .stCheckbox > div {
        background-color: white;
        border-radius: 10px;
        padding: 10px;
    }
    .chat-message {
        padding: 15px;
        margin: 10px 0;
        border-radius: 10px;
        background-color: white;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 20%;
    }
    .ai-message {
        background-color: #f3e5f5;
        margin-right: 20%;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar for models and project info
with st.sidebar:
    st.title("🤖 AI Agent Hub")
    st.markdown("---")
    
    # Model Information
    st.subheader("📋 Available Models")
    
    st.markdown("**llama-3.3-70b-versatile**")
    st.markdown("The most capable model in our lineup, designed for complex tasks that require deep understanding and accurate responses. While it may take a bit longer to process, it delivers the highest quality outputs for sophisticated queries.")
    
    st.markdown("**llama-3.1-8b-instant**")
    st.markdown("A fast and efficient model optimized for quick responses. Perfect for simple queries and real-time interactions where speed is prioritized over complexity. Uses fewer resources while maintaining good performance.")
    
    st.markdown("**openai/gpt-oss-20b**")
    st.markdown("An open-source GPT model that provides balanced performance across various tasks. Offers a good middle ground between speed and capability, making it suitable for general-purpose applications.")
    
    st.markdown("---")
    
    # Project Information
    st.subheader("📊 Project Info")
    st.markdown("**Features:**")
    st.markdown("✅ Personalized AI Agents")
    st.markdown("✅ Web Search Integration")
    st.markdown("✅ Multiple Model Support")
    st.markdown("✅ Real-time Chat Interface")
    
    st.markdown("**Tech Stack:**")
    st.markdown("• LangGraph + LangChain")
    st.markdown("• FastAPI Backend")
    st.markdown("• Streamlit Frontend")
    st.markdown("• Groq API (Free Tier)")
    st.markdown("• Tavily Search (Free Tier)")
    
    st.markdown("---")
    
    # Status indicator
    st.subheader("🔗 Connection Status")
    try:
        response = requests.get("http://127.0.0.1:9999/docs", timeout=2)
        st.success("✅ Backend Connected")
    except:
        st.error("❌ Backend Disconnected")
        st.markdown("Run `python backend.py` to start the server")

# Main content area
st.title("🚀 AI Agent Chat Interface")
st.markdown("Create and interact with personalized AI agents!")

# Create two equal columns for symmetry
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("⚙️ Agent Configuration")
    
    # System prompt
    system_prompt = st.text_area(
        "Define your AI Agent's personality:", 
        height=68, 
        placeholder="Example: You are a helpful teacher who explains complex topics in simple terms...",
        help="This defines how your AI agent will behave and respond"
    )
    
    # Model selection
    MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "openai/gpt-oss-20b"]
    
    provider = st.radio("Select Provider:", ("Groq",), help="Currently only Groq is supported")
    selected_model = st.selectbox("Select Model:", MODEL_NAMES_GROQ, help="Choose the AI model for your agent")
    
    # Additional options
    allow_web_search = st.checkbox("Enable Web Search", help="Allow the agent to search the web for current information")

with col2:
    st.subheader("💬 Chat Interface")
    
    # Chat input
    user_query = st.text_area(
        "Enter your message:", 
        height=100, 
        placeholder="Ask your AI agent anything!",
        help="Type your question or request here"
    )
    
    # Send button
    if st.button("🚀 Send Message", type="primary", use_container_width=True):
        if user_query.strip():
            with st.spinner("🤔 AI Agent is thinking..."):
                try:
                    payload = {
                        "model_name": selected_model,
                        "model_provider": provider,
                        "system_prompt": system_prompt,
                        "messages": [user_query],
                        "allow_search": allow_web_search
                    }
                    
                    response = requests.post("http://127.0.0.1:9999/chat", json=payload, timeout=30)
                    
                    if response.status_code == 200:
                        response_data = response.json()
                        if "error" in response_data:
                            st.error(f"❌ Error: {response_data['error']}")
                        else:
                            # Store response in session state for display below
                            st.session_state['ai_response'] = response_data
                    else:
                        st.error(f"❌ Server Error: {response.status_code}")
                        
                except requests.exceptions.ConnectionError:
                    st.error("❌ Cannot connect to backend server. Please make sure `python backend.py` is running.")
                except requests.exceptions.Timeout:
                    st.error("⏰ Request timed out. The AI agent is taking too long to respond.")
                except Exception as e:
                    st.error(f"❌ Unexpected error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a message before sending.")

# Centered Response Section
st.markdown("---")

# Display response in center if available
if 'ai_response' in st.session_state:
    st.markdown("### 🤖 Agent Response")
    
    # Center the response using columns
    col_left, col_center, col_right = st.columns([1, 2, 1])
    
    with col_center:
        st.markdown(f'<div class="chat-message ai-message" style="text-align: center; margin: 0 auto;">{st.session_state["ai_response"]}</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>🤖 AI Agent Hub | Powered by LangGraph, Groq, and Tavily</p>
    <p>Built with ❤️ using Streamlit</p>
</div>
""", unsafe_allow_html=True)



