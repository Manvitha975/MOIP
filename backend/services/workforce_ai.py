from backend.services.gemini import model

def workforce_chat(user_query):

    prompt = f"""
You are MOIP Workforce Copilot.

You assist maritime workers, supervisors, and port operators.

Answer professionally.

Keep answers concise.

If the question involves:

- SOPs
- Cargo handling
- Emergency procedures
- PPE
- Safety
- Port operations
- Maritime terminology

Answer according to maritime best practices.

Question:

{user_query}
"""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"""
⚠️ AI Service Busy

{str(e)}

Please retry after a few seconds.
"""