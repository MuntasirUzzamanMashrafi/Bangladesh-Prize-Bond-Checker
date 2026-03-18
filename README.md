# Bangladesh Prize Bond Checker 🇧🇩

A full-stack Python application built with Streamlit to automatically check your Bangladesh Prize Bond numbers against official Bangladesh Bank draw result PDFs.

## Features
- **Upload Multiple PDFs**: Upload up to 8 prize bond result PDFs at once.
- **Smart Extraction**: Automatically extracts 7-digit winning numbers and identifies prize categories (1st, 2nd, 3rd, 4th, 5th).
- **Bangla Digit Support**: Handles numerals in Bangla (`০-৯`) seamlessly.
- **Flexible Number Input**:
  - Comma or newline-separated lists.
  - Prefixed series numbers (e.g., `KA-0017777` will be processed as `0017777`).
- **Range Support**: Generate numbers automatically between a "From" and "To" range.
- **Save Results**: Export your matching results to a `.csv` file.

## Requirements
Make sure you have Python 3.8+ installed.

## Setup Instructions

1. **Navigate to the application folder:**
   Ensure you are in the `prize_bond_code` directory in your terminal.

2. **Install the required dependencies:**
   Run the following command in your terminal:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application:**
   Start the Streamlit web server:
   ```bash
   streamlit run app.py
   ```

4. **Using the App:**
   - The app will automatically open in your default web browser (usually at `http://localhost:8501`).
   - Upload your PDFs on the left sidebar. Wait for the extraction to finish.
   - Enter your bond numbers in the main area (List/Range options available).
   - Click **Check Matches**!

## Notes
- If an uploaded PDF is a scanned image without text layers, pure text extraction might miss numbers. Standard official PDFs from Bangladesh Bank work flawlessly.
- Duplicate numbers in your input are automatically filtered out.
