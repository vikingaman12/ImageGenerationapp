import os
import requests
import base64
from dotenv import load_dotenv
import streamlit as st
import subprocess

load_dotenv()

st.title("Generate Images with AI")

def get_access_token():
    """Retrieves the access token from gcloud."""
    try:
        # Execute the gcloud command to get the access token
        result = subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        st.error(f"Failed to retrieve access token. Make sure 'gcloud' is installed and authenticated. Error: {e}")
        return None

def generate_image(question, access_token):
    if access_token is None:
        st.write("Access token is not available.")
        return

    # NOTE: The prompt enhancement feature using Google's generative AI has been
    # temporarily removed as it was causing the application to crash due to missing
    # API key credentials in the environment. The user's prompt is now used directly
    # to generate the image.

    # Create JSON data with the user's prompt
    json_data = {
        "instances": [
            {
                "prompt": question
            }
        ],
        "parameters": {
            "sampleCount": 1
        }
    }

    # Define the endpoint URL
    url = "https://us-central1-aiplatform.googleapis.com/v1/projects/elite-ethos-415705/locations/us-central1/publishers/google/models/imagegeneration@005:predict"

    # Set up the headers with the provided access token
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json; charset=utf-8"
    }

    # Make the POST request
    st.write("Generating image...")
    response = requests.post(url, headers=headers, json=json_data)

    # Check if the request was successful
    if response.status_code == 200:
        # Extract and decode the base64-encoded image data
        predictions = response.json().get('predictions', [])
        if predictions:
            for i, prediction in enumerate(predictions):
                if 'bytesBase64Encoded' in prediction:
                    encoded_image = prediction['bytesBase64Encoded']
                    decoded_image = base64.b64decode(encoded_image)

                    # Display the decoded image in the Streamlit app
                    st.image(decoded_image, caption=f"Generated Image for '{question}'", use_column_width=True)
        else:
            st.write("No predictions found in the response.")
    else:
        st.error(f"Request failed with status code {response.status_code}.")
        st.error(response.text)

# Streamlit UI
question = st.text_input("Enter your prompt :")
if st.button("Generate Image"):
    if question:
        access_token = get_access_token()
        if access_token:
            generate_image(question, access_token)
    else:
        st.warning("Please enter a prompt.")