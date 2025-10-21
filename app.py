import streamlit as st
import os
import PyPDF2
from fuzzywuzzy import fuzz

# Function to extract text from all PDFs
def extract_text_from_pdfs(folder_path):
    text_data = ""
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            with open(os.path.join(folder_path, file), "rb") as pdf_file:
                reader = PyPDF2.PdfReader(pdf_file)
                for page in reader.pages:
                    text_data += page.extract_text()
    return text_data

# Load PDFs from all folders
data_dir = "data"
folders = ["ramp", "policies", "guidelines"]
pdf_texts = {}

for folder in folders:
    pdf_texts[folder] = extract_text_from_pdfs(os.path.join(data_dir, folder))

st.title("MSME Chatbot 🤖")
st.write("Ask any question related to MSME documents")

user_input = st.text_input("Your Question:")

if user_input:
    best_match = ""
    best_score = 0
    best_folder = ""

    for folder, text in pdf_texts.items():
        score = fuzz.partial_ratio(user_input.lower(), text.lower())
        if score > best_score:
            best_score = score
            best_folder = folder
            best_match = text[:500]  # show first few characters

    st.subheader(f"Closest match found in: {best_folder.upper()}")
    st.write(best_match)
