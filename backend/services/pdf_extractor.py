import fitz

def extract_text_from_pdf(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    print("=" * 50)

    print(f"Total Pages: {len(doc)}")

    for i, page in enumerate(doc):

        page_text = page.get_text("text")

        print(f"Page {i+1}: {len(page_text)} characters")

        if len(page_text) > 0:
            print(page_text[:200])  # print first 200 characters

        text += page_text

    doc.close()

    print("=" * 50)

    return text