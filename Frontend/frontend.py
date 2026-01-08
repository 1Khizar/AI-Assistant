import streamlit as st
from Backend.backend import chatbot, retrieve_all_threads
from langchain_core.messages import HumanMessage
import uuid

# ****************************** Page Config *******************************
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ****************************** Custom CSS *******************************
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 0;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0f1e 0%, #1a1a2e 100%);
        border-right: 2px solid rgba(94, 129, 244, 0.3);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 2rem;
    }
    
    /* Sidebar title */
    .sidebar-title {
        color: #5e81f4;
        text-align: center;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 2rem;
        padding: 1rem;
        background: rgba(94, 129, 244, 0.1);
        border-radius: 15px;
        border: 1px solid rgba(94, 129, 244, 0.3);
    }
    
    /* New Chat Button */
    div[data-testid="stSidebar"] button[kind="primary"] {
        width: 100%;
        background: linear-gradient(135deg, #5e81f4 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 20px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(94, 129, 244, 0.4);
        margin-bottom: 2rem;
    }
    
    div[data-testid="stSidebar"] button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(94, 129, 244, 0.6);
        background: linear-gradient(135deg, #8b5cf6 0%, #5e81f4 100%);
    }
    
    /* Conversation buttons */
    div[data-testid="stSidebar"] button[kind="secondary"] {
        background: rgba(94, 129, 244, 0.1);
        color: #e0e0e0;
        border: 1px solid rgba(94, 129, 244, 0.2);
        border-radius: 10px;
        padding: 12px 15px;
        margin: 8px 0;
        width: 100%;
        text-align: left;
        transition: all 0.3s ease;
        font-size: 0.9rem;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    
    div[data-testid="stSidebar"] button[kind="secondary"]:hover {
        background: rgba(94, 129, 244, 0.25);
        border-color: #5e81f4;
        transform: translateX(5px);
        box-shadow: 0 4px 15px rgba(94, 129, 244, 0.3);
    }
    
    /* Active conversation button */
    div[data-testid="stSidebar"] button[kind="secondary"].active {
        background: rgba(94, 129, 244, 0.3);
        border-color: #5e81f4;
    }
    
    /* Chat messages container */
    .stChatFloatingInputContainer {
        bottom: 20px;
        background: transparent;
    }
    
    /* Chat messages */
    div[data-testid="stChatMessageContent"] {
        background: transparent;
    }
    
    div[data-testid="stChatMessage"] {
        border-radius: 15px;
        padding: 1rem;
        margin: 0.8rem 0;
        animation: fadeIn 0.4s ease-out;
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* User messages */
    div[data-testid="stChatMessage"][data-testid*="user"] {
        background: linear-gradient(135deg, #5e81f4 0%, #8b5cf6 100%);
    }
    
    div[data-testid="stChatMessage"][data-testid*="user"] p {
        color: white !important;
    }
    
    /* Assistant messages */
    div[data-testid="stChatMessage"][data-testid*="assistant"] {
        background: rgba(255, 255, 255, 0.95);
    }
    
    div[data-testid="stChatMessage"][data-testid*="assistant"] p {
        color: #1a1a2e !important;
    }
    
    /* Chat input */
    .stChatInputContainer {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 10px;
        backdrop-filter: blur(10px);
    }
    
    .stChatInputContainer input {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 12px;
        border: 2px solid rgba(94, 129, 244, 0.3);
        color: #1a1a2e;
    }
    
    .stChatInputContainer input:focus {
        border-color: #5e81f4;
        box-shadow: 0 0 20px rgba(94, 129, 244, 0.3);
    }
    
    /* Sidebar section header */
    .sidebar-section {
        color: #8b5cf6;
        font-size: 1rem;
        font-weight: 600;
        margin: 1.5rem 0 1rem 0;
        padding: 0.5rem;
        border-left: 3px solid #5e81f4;
        padding-left: 0.8rem;
    }
    
    /* Header title */
    .main-header {
        text-align: center;
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 1rem 0 0.5rem 0;
        padding-top: 1rem;
        text-shadow: 0 2px 10px rgba(94, 129, 244, 0.5);
    }
    
    .sub-header {
        text-align: center;
        color: rgba(255, 255, 255, 0.7);
        font-size: 1.1rem;
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
    }
    
    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 4rem 2rem;
        color: rgba(255, 255, 255, 0.6);
    }
    
    .empty-state-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    
    .empty-state h3 {
        color: white;
        margin-bottom: 0.5rem;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(94, 129, 244, 0.5);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(94, 129, 244, 0.8);
    }
    
    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Fix chat input positioning */
    section[data-testid="stChatInput"] {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(to top, #16213e 80%, transparent);
        padding: 1rem 0;
        z-index: 100;
    }
    
    /* Add padding to main content for fixed input */
    .main .block-container {
        padding-bottom: 6rem;
    }
    
    /* Ensure header scrolls with content */
    .main-header, .sub-header {
        position: relative;
    }
</style>
""", unsafe_allow_html=True)

# ****************************** Utility Functions *******************************
def generate_thread_id():
    return str(uuid.uuid4())

def generate_conversation_title(first_message):
    """Generate a smart title from the first message"""
    if not first_message:
        return "💬 New Chat"
    
    # Take first 35 characters
    title = first_message.strip()[:35]
    if len(first_message) > 35:
        title += "..."
    
    return title if title else "💬 New Chat"

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    st.session_state['message_history'] = []
    st.session_state['conversation_titles'][thread_id] = "💬 New Chat"
    add_thread(thread_id)
    
def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].insert(0, thread_id)
    
def load_conversation(thread_id):
    return chatbot.get_state(config={'configurable': {'thread_id': thread_id}}).values['messages']
 
def update_conversation_title(thread_id, first_user_message):
    """Update conversation title based on first user message"""
    if first_user_message:
        st.session_state['conversation_titles'][thread_id] = generate_conversation_title(first_user_message)

# *************************** Session Setup *******************************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()

if 'conversation_titles' not in st.session_state:
    st.session_state['conversation_titles'] = {}
    # Load titles for existing threads
    for thread_id in st.session_state['chat_threads']:
        try:
            messages = load_conversation(thread_id)
            for msg in messages:
                if isinstance(msg, HumanMessage) and msg.content:
                    st.session_state['conversation_titles'][thread_id] = generate_conversation_title(msg.content)
                    break
            if thread_id not in st.session_state['conversation_titles']:
                st.session_state['conversation_titles'][thread_id] = "💬 Chat"
        except:
            st.session_state['conversation_titles'][thread_id] = "💬 Chat"

add_thread(st.session_state['thread_id'])

if st.session_state['thread_id'] not in st.session_state['conversation_titles']:
    st.session_state['conversation_titles'][st.session_state['thread_id']] = "💬 New Chat"

# ****************************** Sidebar UI *******************************
with st.sidebar:
    st.markdown("<div class='sidebar-title'>🤖 AI Chatbot</div>", unsafe_allow_html=True)
    
    if st.button("✨ New Chat", key="new_chat", type="primary", use_container_width=True):
        reset_chat()
        st.rerun()
    
    st.markdown("<div class='sidebar-section'>💬 Conversations</div>", unsafe_allow_html=True)
    
    if not st.session_state['chat_threads']:
        st.markdown("""
            <div style='text-align: center; padding: 2rem; color: rgba(255,255,255,0.4);'>
                <p style='font-size: 2.5rem; margin-bottom: 0.5rem;'>💭</p>
                <p>No conversations yet</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        for thread_id in st.session_state['chat_threads']:
            title = st.session_state['conversation_titles'].get(thread_id, "💬 Chat")
            
            # Check if this is the active conversation
            is_active = thread_id == st.session_state['thread_id']
            button_label = f"{'🟢 ' if is_active else '⚪ '}{title}"
            
            if st.button(button_label, key=f"thread_{thread_id}", type="secondary", use_container_width=True):
                if thread_id != st.session_state['thread_id']:
                    st.session_state['thread_id'] = thread_id
                    messages = load_conversation(thread_id)
                    
                    temp_messages = []
                    for msg in messages:
                        if isinstance(msg, HumanMessage):
                            role = 'user'
                        else:
                            role = 'assistant'
                        temp_messages.append({'role': role, 'content': msg.content})
                    
                    st.session_state['message_history'] = temp_messages
                    st.rerun()

# ****************************** Main UI *******************************
st.markdown("<h1 class='main-header'>🤖 AI Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-header'>Your intelligent conversation partner</p>", unsafe_allow_html=True)

# Display chat messages
if not st.session_state['message_history']:
    st.markdown("""
        <div class='empty-state'>
            <div class='empty-state-icon'>💬</div>
            <h3>Start a conversation</h3>
            <p>Ask me anything! I'm here to help you.</p>
        </div>
    """, unsafe_allow_html=True)
else:
    for message in st.session_state['message_history']:
        with st.chat_message(message['role'], avatar="👤" if message['role'] == 'user' else "🤖"):
            st.markdown(message['content'])

# Chat input - this will stay at the bottom
user_input = st.chat_input('Type your message here...', key="chat_input")

if user_input:
    # Add user message to history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    
    # Update conversation title if it's the first message
    if len(st.session_state['message_history']) == 1 or st.session_state['conversation_titles'][st.session_state['thread_id']] == "💬 New Chat":
        update_conversation_title(st.session_state['thread_id'], user_input)
    
    # Display user message immediately
    with st.chat_message('user', avatar="👤"):
        st.markdown(user_input)
    
    CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}
    
    # Get AI response
    with st.chat_message('assistant', avatar="🤖"):
        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode='messages'
            )
        )
    
    # Add AI response to history
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    st.rerun()