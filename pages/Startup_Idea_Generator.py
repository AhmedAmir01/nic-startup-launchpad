import streamlit as st
from groq import Groq

st.set_page_config(page_title="Startup Generator", page_icon="💡")

st.title("💡 Startup Idea Generator")
st.write("Fill in the details below and get a complete startup plan!")

st.markdown("---")

# --- Step 1: Problem Statement ---
st.markdown("### Step 1 — What problem are you solving?")
problem = st.text_area(
    "Describe the problem in your own words",
    placeholder="e.g. Pakistani sellers cannot use Shopify because it is too expensive and does not support JazzCash, Easypaisa or local couriers like TCS and Leopards...",
    height=120,
    label_visibility="collapsed"
)

st.markdown("---")

# --- Step 2: Industry & Market ---
st.markdown("### Step 2 — Select your industry and market")

col1, col2 = st.columns(2)

with col1:
    industry = st.selectbox(
        "Industry",
        ["AgriTech", "HealthTech", "EdTech", "Fintech", "E-Commerce",
         "Logistics", "AI / Software", "FoodTech", "CleanEnergy", "Other"]
    )

with col2:
    market = st.selectbox(
        "Target Market",
        ["Pakistan", "South Asia", "Middle East", "Global"]
    )

st.markdown("---")

# --- Generate Button ---
if st.button("🚀 Generate My Startup Plan", type="primary"):

    # Validation
    if len(problem.strip()) < 15:
        st.warning("⚠️ Please describe your problem in a bit more detail!")

    else:
        # Build the prompt
        prompt = f"""
You are a startup advisor for the National Incubation Center Pakistan.
Create a complete startup plan based on the following inputs:

- Problem: {problem}
- Industry: {industry}
- Target Market: {market}

Write the plan in Markdown with these sections:
1. Startup Name & Tagline
2. Problem & Opportunity
3. Solution
4. Target Customers
5. Revenue Model
6. Competitors & Our Advantage
7. MVP (what to build first)
8. 6-Month Roadmap
9. Team Needed
10. Elevator Pitch (2 sentences for investors)

Be specific, practical, and focused on the Pakistani market where relevant.
"""

        # Call Groq API
        with st.spinner("⏳ Generating your startup plan... please wait"):
            try:
                client = Groq(api_key=st.secrets["GROQ_API_KEY"])

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=1500,
                )

                plan = response.choices[0].message.content

                # Show result
                st.success("✅ Your startup plan is ready!")
                st.markdown("---")
                st.markdown(plan)
                st.markdown("---")

                # Download button
                st.download_button(
                    label="📥 Download Plan",
                    data=plan,
                    file_name="my_startup_plan.md",
                    mime="text/markdown"
                )

            except Exception as e:
                st.error(f"❌ Something went wrong: {e}")

st.markdown("---")
st.caption("Built for National Incubation Center · Developed by Muhammad Ahmed")
