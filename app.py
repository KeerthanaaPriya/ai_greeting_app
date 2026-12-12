import streamlit as st
from google import genai

# Page setup
st.set_page_config(
    page_title="AI Greeting Card Assistant",
    page_icon="💌"
)

# Get API key securely
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("Gemini API key not found. Please check secrets.toml.")
    st.stop()

# Configure Gemini
client = genai.Client(api_key=api_key)

# Application title
st.title("💌 AI Greeting Card Assistant")
st.write("Create beautiful personalized greeting messages using AI!")

# User inputs
occasion = st.text_input("Enter the occasion", placeholder="Birthday")

recipient = st.text_input("Who is the recipient?", placeholder="My best friend")

tone = st.selectbox(
    "Choose the tone",
    ["Funny", "Formal", "Heartfelt"]
)

# Generate button
if st.button("Generate Message"):

    if occasion.strip() == "" or recipient.strip() == "":
        st.warning("Please fill in all the fields.")

    else:
        # Construct the prompt
        prompt = f"""
        You are a creative greeting card writer.

        Write a beautiful and personalized greeting
        message for the following details:

        Occasion: {occasion}
        Recipient: {recipient}
        Tone: {tone}

        Make the message meaningful, natural,
        creative and suitable for a greeting card.

        Do not include unnecessary explanations.
        """

        try:
            with st.spinner("Creating your greeting..."):

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            st.subheader("🎉 Your Greeting Message")
            st.markdown(response.text)

        except Exception as e:
            st.error(f"Something went wrong: {e}")