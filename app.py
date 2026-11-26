"""AI Study Buddy — turn notes or a PDF chapter into a revision pack."""

import os
from io import BytesIO

import streamlit as st
from google import genai
from google.genai import types
from pypdf import PdfReader


st.set_page_config(page_title="AI Study Buddy", page_icon="📚", layout="wide")


def extract_pdf_text(uploaded_file) -> str:
    """Return readable text from an uploaded PDF."""
    reader = PdfReader(BytesIO(uploaded_file.getvalue()))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()


def create_revision_pack(notes: str) -> str:
    """Ask Gemini for consistently formatted revision material."""
    api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", "")
    if not api_key:
        raise ValueError("No Gemini API key found.")

    prompt = f"""
You are a friendly study assistant. Create a concise revision pack from the notes below.
Use only facts supported by the notes. Keep language simple for a student.

Return Markdown using exactly these headings:
## Quick Summary
- Write 5 to 6 short bullet points.

## Practice Quiz
Create exactly 5 multiple-choice questions. Number them 1–5. Each question must have
four choices labelled A, B, C, D, followed by a separate line: **Answer: X — short reason**.

## Key Terms
Give exactly 3 important terms in this format: **Term** — simple meaning.

Notes:
{notes}
"""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.3),
    )
    return response.text


st.title("📚 AI Study Buddy")
st.caption("Turn your notes into a quick summary, quiz, and key-term guide.")

with st.sidebar:
    st.header("How it works")
    st.write("1. Paste notes or upload a text-based PDF.")
    st.write("2. Click **Create Revision Pack**.")
    st.write("3. Review the AI-generated material.")
    st.divider()
    st.caption("Add `GEMINI_API_KEY` to `.streamlit/secrets.toml` or your environment before starting.")

left, right = st.columns(2)
with left:
    pasted_notes = st.text_area(
        "Paste your notes or chapter paragraph",
        height=280,
        placeholder="Example: Photosynthesis is the process by which green plants...",
    )
with right:
    uploaded_pdf = st.file_uploader("Or upload a PDF", type=["pdf"])
    if uploaded_pdf:
        st.info(f"Selected: {uploaded_pdf.name}")

if st.button("Create Revision Pack ✨", type="primary", use_container_width=True):
    notes = pasted_notes.strip()
    if uploaded_pdf:
        try:
            pdf_text = extract_pdf_text(uploaded_pdf)
            notes = f"{notes}\n\n{pdf_text}".strip()
        except Exception as error:
            st.error(f"I couldn't read that PDF: {error}")
            notes = ""

    if len(notes) < 30:
        st.warning("Please paste at least a short paragraph or upload a text-based PDF.")
    else:
        with st.spinner("Making your revision pack..."):
            try:
                st.session_state.revision_pack = create_revision_pack(notes[:30000])
            except ValueError:
                st.error("Add your Gemini API key first. See the README for setup steps.")
            except Exception as error:
                st.error(f"Gemini could not create the revision pack: {error}")

if "revision_pack" in st.session_state:
    st.divider()
    st.subheader("Your Revision Pack")
    st.markdown(st.session_state.revision_pack)
    st.download_button(
        "Download as Markdown",
        data=st.session_state.revision_pack,
        file_name="revision_pack.md",
        mime="text/markdown",
    )
