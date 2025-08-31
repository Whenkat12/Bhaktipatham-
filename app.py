import streamlit as st
from streamlit_option_menu import option_menu
from PIL import Image
import pandas as pd
import streamlit.components.v1 as components  # <-- Added for embedding Dify chatbot

# App title
st.set_page_config(page_title="Bhaktipatham", layout="wide")

# Sidebar menu with icons
with st.sidebar:
    selected = option_menu(
        menu_title="Bhakthipatham 🕉️",
        options=["Home", "Temples", "Rituals", "Add New Temple", "Add New Ritual", "AI Assistant"],
        icons=["house", "bank", "book", "plus-circle", "plus-square", "robot", "people"],
        menu_icon="cast",
        default_index=0,
    )

# Home Page
if selected == "Home":
    st.markdown("<h1 style='text-align: center;'>🛕 Welcome to Bhaktipatham</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Your spiritual guide to discovering temples, rituals, and sacred knowledge...</p>", unsafe_allow_html=True)

    try:
        image = Image.open("temple_image.png")
        st.image(image, caption='Bhaktipatham', use_column_width=True)
    except FileNotFoundError:
        st.warning("temple_image.png not found. Please upload it to your project folder.")

# Temples Page
elif selected == "Temples":
    st.header("🛕 Temples")
    temple_df = pd.read_csv("temples.csv") if "temples.csv" in st.session_state else pd.DataFrame()
    if not temple_df.empty:
        for index, row in temple_df.iterrows():
            st.subheader(row['name'].title())
            st.image(row['image'], caption=row['name'], use_column_width=True)
            st.markdown(f"**Location:** {row['location']}")
            st.markdown(row['description'])
            st.markdown("---")
    else:
        st.info("No temples added yet.")

# Rituals Page
elif selected == "Rituals":
    st.header("📜 Rituals")
    ritual_df = pd.read_csv("rituals.csv") if "rituals.csv" in st.session_state else pd.DataFrame()
    if not ritual_df.empty:
        for index, row in ritual_df.iterrows():
            st.subheader(row['name'].title())
            st.markdown(f"**Description:** {row['description']}")
            st.markdown("---")
    else:
        st.info("No rituals added yet.")

# Add New Temple Page
elif selected == "Add New Temple":
    st.header("➕ Add New Temple")
    with st.form("temple_form"):
        name = st.text_input("Temple Name")
        location = st.text_input("Location")
        description = st.text_area("Description")
        image_url = st.text_input("Image URL")
        submitted = st.form_submit_button("Add Temple")
        if submitted:
            new_entry = pd.DataFrame([[name, location, description, image_url]],
                                     columns=["name", "location", "description", "image"])
            if "temples.csv" in st.session_state:
                temple_df = pd.read_csv("temples.csv")
                temple_df = pd.concat([temple_df, new_entry], ignore_index=True)
            else:
                temple_df = new_entry
            temple_df.to_csv("temples.csv", index=False)
            st.success(f"{name} added successfully!")

# Add New Ritual Page
elif selected == "Add New Ritual":
    st.header("➕ Add New Ritual")
    with st.form("ritual_form"):
        name = st.text_input("Ritual Name")
        description = st.text_area("Description")
        submitted = st.form_submit_button("Add Ritual")
        if submitted:
            new_entry = pd.DataFrame([[name, description]], columns=["name", "description"])
            if "rituals.csv" in st.session_state:
                ritual_df = pd.read_csv("rituals.csv")
                ritual_df = pd.concat([ritual_df, new_entry], ignore_index=True)
            else:
                ritual_df = new_entry
            ritual_df.to_csv("rituals.csv", index=False)
            st.success(f"{name} added successfully!")

# AI Assistant Page with Dify Chatbot
elif selected == "AI Assistant":
    st.header("🤖 Temple AI Assistant")

    # 🔁 Replace with your actual Dify chatbot iframe URL
    dify_chat_url = "https://udify.app/chat/IaH9ZesLoJb6mFIF"  # <- REPLACE THIS URL

    components.iframe(dify_chat_url, height=700, width=1000)

# About Us
elif selected == "About Us":
    st.header("👥 About Bhaktipatham")
    st.write("Bhaktipatham is your guide to exploring the spiritual world of temples, rituals, and divine knowledge.")
