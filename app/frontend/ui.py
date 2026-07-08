import streamlit as st
import requests
import time
from datetime import datetime

from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="Multi AI Agent",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "Multi AI Agent using Groq LLM and Tavily Search"
    }
)

# Custom CSS for better styling
st.markdown("""
    <style>
        .main {
            padding: 2rem;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 2px;
        }
        .response-box {
            background-color: #f0f2f6;
            padding: 20px;
            border-radius: 10px;
            border-left: 4px solid #1f77b4;
        }
        .error-box {
            background-color: #ffcccc;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #d62728;
        }
        .info-box {
            background-color: #e8f4f8;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #17becf;
        }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("🤖 Multi AI Agent")
st.markdown("---")
st.markdown("""
    **Powered by:** Groq LLM + Tavily Search + LangGraph  
    Experience advanced AI reasoning with optional web search capabilities
""")

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("---")
    
    # API Configuration
    st.subheader("Backend Connection")
    api_host = st.text_input("API Host", value="127.0.0.1", key="api_host")
    api_port = st.number_input("API Port", value=9999, min_value=1, max_value=65535, key="api_port")
    API_URL = f"http://{api_host}:{api_port}/chat"
    
    # Model selection
    st.subheader("Model Settings")
    selected_model = st.selectbox(
        "Select AI Model",
        options=settings.ALLOWED_MODEL_NAMES,
        help="Choose the Groq LLM model to use for responses"
    )
    
    # Search settings
    st.subheader("Search Settings")
    allow_web_search = st.checkbox(
        "Enable Web Search",
        value=False,
        help="Enable Tavily web search for real-time information"
    )
    
    if allow_web_search:
        st.info("ℹ️ Web search will be used to find current information")
    
    # Session info
    st.markdown("---")
    st.subheader("Session Info")
    st.write(f"**Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Main content tabs
tab1, tab2, tab3 = st.tabs(["💬 Chat", "📋 History", "ℹ️ Help"])

# Tab 1: Chat interface
with tab1:
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        st.subheader("System Prompt")
        system_prompt = st.text_area(
            "Define your AI Agent behavior:",
            height=100,
            placeholder="Example: You are a helpful assistant specializing in technical topics. Be concise and accurate in your responses.",
            help="Customize how the AI agent should behave and respond"
        )
    
    with col2:
        st.subheader("Model Information")
        st.info(f"📌 **Selected Model:** {selected_model}\n\n"
                f"🔍 **Web Search:** {'Enabled' if allow_web_search else 'Disabled'}")
    
    st.markdown("---")
    
    st.subheader("Your Query")
    user_query = st.text_area(
        "Enter your question or prompt:",
        height=150,
        placeholder="Ask me anything...",
        help="Type your question or task for the AI agent"
    )
    
    # Button and response handling
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        submit_button = st.button(
            "🚀 Ask Agent",
            use_container_width=True,
            type="primary"
        )
    
    with col2:
        clear_button = st.button(
            "🗑️ Clear",
            use_container_width=True
        )
    
    with col3:
        copy_button = st.button(
            "📋 Demo Query",
            use_container_width=True
        )
    
    if clear_button:
        st.rerun()
    
    if copy_button:
        st.session_state.demo_query = "What are the latest developments in artificial intelligence as of today?"
        st.rerun()
    
    # Check if demo query is set
    if "demo_query" in st.session_state and submit_button is False:
        user_query = st.session_state.demo_query
    
    # Process request
    if submit_button and user_query.strip():
        if not system_prompt.strip():
            st.warning("⚠️ Please provide a system prompt to guide the AI agent")
        else:
            payload = {
                "model_name": selected_model,
                "system_prompt": system_prompt,
                "messages": [user_query],
                "allow_search": allow_web_search
            }
            
            try:
                with st.spinner("🔄 Agent is thinking..."):
                    logger.info(f"Sending request to backend: {API_URL}")
                    
                    response = requests.post(
                        API_URL,
                        json=payload,
                        timeout=120
                    )
                    
                    if response.status_code == 200:
                        agent_response = response.json().get("response", "")
                        logger.info("Successfully received response from backend")
                        
                        st.markdown("---")
                        st.subheader("✨ Agent Response")
                        st.markdown(
                            f'<div class="response-box">{agent_response.replace(chr(10), "<br>")}</div>',
                            unsafe_allow_html=True
                        )
                        
                        # Response copy button
                        st.download_button(
                            label="📥 Download Response",
                            data=agent_response,
                            file_name=f"response_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain"
                        )
                    
                    elif response.status_code == 400:
                        logger.error("Invalid request parameters")
                        st.markdown(
                            f'<div class="error-box">❌ <strong>Error:</strong> Invalid model or request parameters</div>',
                            unsafe_allow_html=True
                        )
                    
                    else:
                        logger.error(f"Backend returned status code: {response.status_code}")
                        st.markdown(
                            f'<div class="error-box">❌ <strong>Error:</strong> Backend error (Status: {response.status_code})</div>',
                            unsafe_allow_html=True
                        )
            
            except requests.exceptions.Timeout:
                logger.error("Request timeout")
                st.markdown(
                    f'<div class="error-box">❌ <strong>Timeout Error:</strong> The request took too long. Please try again.</div>',
                    unsafe_allow_html=True
                )
            
            except requests.exceptions.ConnectionError:
                logger.error(f"Connection error to backend: {API_URL}")
                st.markdown(
                    f'<div class="error-box">❌ <strong>Connection Error:</strong> Cannot connect to backend at {API_URL}. Make sure the backend is running.</div>',
                    unsafe_allow_html=True
                )
            
            except Exception as e:
                logger.error(f"Error occurred while sending request: {str(e)}")
                st.markdown(
                    f'<div class="error-box">❌ <strong>Error:</strong> {str(CustomException("Failed to communicate with backend"))}</div>',
                    unsafe_allow_html=True
                )

# Tab 2: Query History
with tab2:
    st.subheader("Query History")
    st.info("ℹ️ Query history tracking will be available in future versions")
    st.markdown("""
        **Planned Features:**
        - Save and view previous queries
        - Query analytics and statistics
        - Export conversation history
        - Bookmark important responses
    """)

# Tab 3: Help and Documentation
with tab3:
    st.subheader("Help & Documentation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            ### 🎯 How to Use
            1. **Configure Settings** - Adjust model and search settings in the sidebar
            2. **Set System Prompt** - Define how you want the AI to behave
            3. **Enter Query** - Ask your question or provide a task
            4. **Get Response** - Click "Ask Agent" and wait for the response
            
            ### 📊 Features
            - **Multiple LLM Models** - Choose between different Groq models
            - **Web Search** - Enable real-time web search for current information
            - **Customizable Behavior** - System prompts guide agent responses
            - **Response Download** - Save responses locally as text files
        """)
    
    with col2:
        st.markdown("""
            ### ⚙️ Technical Details
            - **Backend:** FastAPI
            - **LLM Provider:** Groq
            - **Search Engine:** Tavily
            - **Agent Framework:** LangGraph (ReAct agent)
            - **Frontend:** Streamlit
            
            ### 🐛 Troubleshooting
            - **Backend Connection Error** - Ensure backend is running on the configured host/port
            - **API Timeout** - Complex queries may take longer, check internet connection
            - **Invalid Model** - Only Groq models in the dropdown are supported
            - **API Key Issues** - Verify GROQ_API_KEY and TAVILY_API_KEY in .env file
        """)
    
    st.markdown("---")
    st.markdown("**Version:** 0.1 | **Author:** Sanwal Bilal")

        

