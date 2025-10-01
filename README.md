# AI-Powered Image Generation App

This Streamlit application allows you to generate images from text prompts using Google's generative AI models. The app takes a user's prompt, enhances it using a language model, and then uses an image generation model to create a high-quality image.

## Features

- **Intuitive UI**: A simple and user-friendly interface built with Streamlit.
- **Prompt Enhancement**: Automatically refines user prompts for better image generation results.
- **Secure Authentication**: Dynamically retrieves access tokens using `gcloud` for secure API requests.
- **Error Handling**: Provides clear feedback on the status of image generation and handles potential errors gracefully.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python**: Version 3.7 or higher
- **Google Cloud SDK**: The `gcloud` command-line tool must be installed and authenticated. You can find installation instructions [here](https://cloud.google.com/sdk/docs/install).

## Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/image-generation-app.git
   cd image-generation-app
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Set up your Google Cloud credentials:**
   - Authenticate with Google Cloud:
     ```bash
     gcloud auth login
     gcloud auth application-default login
     ```
   - Make sure your project is configured:
     ```bash
     gcloud config set project YOUR_PROJECT_ID
     ```

4. **Create a `.env` file** in the root directory and add your Google API key:
   ```
   GOOGLE_API_KEY="your-google-api-key"
   ```

## How to Run the App

1. **Start the Streamlit app:**
   ```bash
   streamlit run imagegenapp.py
   ```

2. **Open your browser** and navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

3. **Enter a text prompt** in the input box and click "Generate Image." The app will:
   - Generate a more detailed prompt.
   - Fetch an access token.
   - Send a request to the image generation API.
   - Display the generated image.

## Code Overview

- **`imagegenapp.py`**: The main application file containing the Streamlit UI and logic for generating images.
  - `get_access_token()`: Retrieves a fresh access token from `gcloud`.
  - `generate_image()`:
    - Enhances the user's prompt.
    - Makes a POST request to the image generation API.
    - Decodes and displays the resulting image.

## Contributing

Contributions are welcome! If you have any suggestions or find any issues, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.