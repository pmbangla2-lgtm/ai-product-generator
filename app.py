import streamlit as st
import ai_client
import time
st.set_page_config(
    page_title="AI Describer",
    page_icon="#",
    layout="centered"
)

st.title("AI Product Description Generator")
st.markdown("Enter your product details below, and let AI generate a professional description.")
st.divider()
product_name=st.text_input("Product Name",placeholder="e.g., Ultra-Comfort Running Shoes")
product_features=st.text_area("Key Features",placeholder="e.g., Lightweight, memory foam sole, water-resistant, breathable mesh")
col1, col2=st.columns(2)
with col1:
    target_audience=st.text_input("Target Audience", placeholder="e.g., Marathon runners")
with col2:
    product_category=st.text_input("Product Category", placeholder="e.g. Footwear")
with st.sidebar:
    st.header("Settings")
    tone_options=["Professional","Casual","Enthusiastic","Humorous"]
    selected_tone= st.selectbox("Choose a Tone", tone_options)
    word_count=st.slider("Word count",min_value=50,max_value=300,value=150,step=25)
    st.info("Powered by Google Gemini AI.")
st.divider()
submit_button=st.button("Generate Description",type="primary")
if submit_button:
    if not product_name or not product_features:
        st.error("Please fill in both Product Name and Key Features.")
    else:
        combined_audience=f"{target_audience} (category: {product_category})"
        with st.spinner("AI is thinking..."):
            response = ai_client.generate_ad_copy(
                product_name,
                product_features,
                combined_audience,
                selected_tone,
                word_count
            )
            if "AI Error" in response:
                st.error(" " + response)
            else:
                st.success("Description Generated!")
                st.markdown(response)