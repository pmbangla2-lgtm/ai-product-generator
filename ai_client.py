import google.generativeai as genai
import streamlit as st
def configure_ai():
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
        genai.configure(api_key=api_key)
        return True 
    except FileNotFoundError:
        print("Error: The .streamlit/secrets.toml file was not found.")
        return False
    except KeyError:
        print("Error: The GOOGLE_API_KEY is missing from secrets.toml.")
        return False
def generate_ad_copy(product_name, product_features, target_audience, tone, length):
    """
    Sends a prompt to Google Gemini and returns the generated text.
    """
    model=genai.GenerativeModel('gemini-flash-latest')
    prompt=f"""
    Act as a professional e-commerce copywriter.
    write a compelling product description based on the details below.
    Product Name : {product_name}
    Key Features : {product_features}
    Target Audience : {target_audience}
    Tone : {tone}
    Instructions:
    - Focus on benefits, not just features.
    - Use the specified tone strictly.
    - The description should be approximately {length} words long.
    - Do NOT include any introductory text like "Here is your description".
    - Just write the description itself.
"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"AI Error: {str(e)}"
if __name__ == "__main__":
    print("---STARTING LOCAL AT TEST---")
    if configure_ai():
        test_name="Solar-Powered Backpack"
        test_features="Charges phone, waterproof, 20L capacity"
        test_audience="Hikers"
        test_tone="Adventurous"
        test_length=100
        print("Sending request to Google...")
        result=generate_ad_copy(test_name,test_features,test_audience,test_tone,test_length)
        print("\n--- AI RESPONSE BELOW ---")
        print(result)
        print("---END OF RESPONSE---")
    else:
        print("Setup failed. Check your secrets.toml file.")