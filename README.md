# AI Study Buddy (Notes to Quiz)

A simple Streamlit prototype that uses the Google Gemini AI model to convert class notes or a text-based PDF into a revision pack.

## What it does

- Accepts pasted notes and/or a PDF upload.
- Uses Gemini to make a 5–6 bullet summary.
- Generates 5 MCQs with answers and short reasons.
- Explains 3 important terms in simple language.
- Lets the user download the result as a Markdown file.

## Setup

1. Install Python 3.10 or newer.
2. In this folder, install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
4. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and replace the placeholder with your key.
5. Start the app:

   ```powershell
   streamlit run app.py
   ```

## How to explain the prototype

`app.py` reads text typed by the user. If a PDF is uploaded, `pypdf` extracts its text. The notes are sent in a structured prompt to Gemini 2.5 Flash, asking it to return a summary, five MCQs, and three key terms in Markdown. Streamlit displays that Markdown clearly in the browser.

For the screenshot, paste a paragraph of study material, click **Create Revision Pack**, and capture the page showing all three output sections.

## Important note

The PDF feature works best with normal text PDFs. Scanned/image-only PDFs need OCR, which this small prototype intentionally does not include.
