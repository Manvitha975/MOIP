from backend.services.gemini import summarize_document

sample = """
Cargo Manifest

Vessel Name: Ocean Star

Arrival Date: 12 July 2026

Cargo: Steel Containers

Certificate Expiry: 20 July 2026
"""

print(summarize_document(sample))