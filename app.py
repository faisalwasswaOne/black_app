import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Black Background Site",
    page_icon="⚫",
    layout="wide"
)

# Custom CSS for black background
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background-color: #000000;
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 0rem;
        padding-bottom: 0rem;
        padding-left: 0rem;
        padding-right: 0rem;
        max-width: 100%;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)
