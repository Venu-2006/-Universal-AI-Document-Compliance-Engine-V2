import streamlit as st

from ui.validate import show as validate_page
from ui.history import show as history_page

st.set_page_config(
    page_title="Enterprise Compliance Engine",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- Sidebar ---------------- #

st.sidebar.image(
    "https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png",
    width=180
)

st.sidebar.title("Enterprise Compliance")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Validate",
        "📜 History",
        
    ]
)

# ---------------- Pages ---------------- #

if page == "🏠 Validate":

    validate_page()

elif page == "📜 History":

    history_page()

