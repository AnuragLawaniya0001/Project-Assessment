import re
import PyPDF2

def extract_text(file):
    """
    Extracts text from uploaded PDF file (Flask file object)
    """
    text_content = []

    try:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text_content.append(page.extract_text() or "")

        return clean_text("\n".join(text_content))

    except Exception as e:
        return f"Error reading PDF: {e}"


def clean_text(text):
    text = re.sub(r'\n+', '\n', text)  # remove extra newlines
    text = re.sub(r'[ \t]+', ' ', text)  # remove extra spaces
    text = text.strip()
    return text



# file_path = fr"Resume2.pdf"
# extracted_text = clean_text(extract_text(file_path))

# print("\n EXTRACTED TEXT:\n")
# print(extracted_text)