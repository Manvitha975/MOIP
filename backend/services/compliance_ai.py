from backend.services.gemini import model


def generate_compliance_report(text):

    prompt = f"""
You are a Maritime Compliance Officer.

Analyze the following maritime document.

Return your answer in EXACTLY this format.

Compliance Score: <0-100>

Risk Level: Low / Medium / High

Missing Information:
- ...

Compliance Issues:
- ...

Recommended Actions:
- ...

Document:

{text}
"""

    response = model.generate_content(prompt)

    return response.text