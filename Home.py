import streamlit as st

st.set_page_config(page_title="NIC Startup Launchpad", page_icon="🚀")

# --- Header ---
st.title("🚀 NIC Startup Launchpad")
st.subheader("AI-Powered Startup Plan Generator")

st.markdown("---")

# --- What this app does ---
st.markdown("### 👋 Welcome!")
st.markdown("""
This app helps **entrepreneurs and students** generate a complete startup business plan using AI.

Just describe your idea — the AI will do the rest!
""")

st.markdown("---")

# --- 3 simple columns showing features ---
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 💡")
    st.markdown("**Enter Your Idea**")
    st.caption("Describe the problem you want to solve")

with col2:
    st.markdown("### 🤖")
    st.markdown("**AI Generates Plan**")
    st.caption("Groq AI builds a complete startup plan")

with col3:
    st.markdown("### 📥")
    st.markdown("**Download It**")
    st.caption("Save your plan as a file")

st.markdown("---")

# --- CTA ---
st.info("👈 Click **Startup Idea Generator** in the sidebar to start!")

st.markdown("---")
st.caption("Built for National Incubation Center · Developed by Muhammad Ahmed")
