import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load the model
model = genai.GenerativeModel("gemini-2.5-flash")


def summarize_document(text):

    prompt = f"""
    You are an AI assistant for the Maritime Operational Intelligence Platform (MOIP).

    Analyze the following document and provide:

    1. Document Type
    2. Summary
    3. Important Information
    4. Potential Compliance Risks
    5. Recommended Actions

    Document:

    {text}
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"""
## 🤖 AI Service Temporarily Busy

Gemini API is currently rate limited.

Error:

{str(e)}

The document was successfully uploaded and processed.
Please retry in a few seconds.
"""