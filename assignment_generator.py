import google.generativeai as genai
from fpdf import FPDF
import os
from dotenv import load_dotenv

# Load API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(" GEMINI_API_KEY not found in .env file!")

genai.configure(api_key=api_key)

#  Generate Assignment using Gemini API
def generate_assignment(topic, word_limit=800):
    try:
        model = genai.GenerativeModel("gemini-2.5-flash-preview-05-20")
        prompt = f"""
        Create a detailed academic assignment on the topic: {topic}.
        Word limit: {word_limit} words.
        Use simple, clear academic language.
        Structure:
        1. Introduction
        2. Main Body
        3. Conclusion
        4. References (APA style)
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating assignment: {e}"

#  Create PDF with Professional Formatting
def create_pdf(content, filename="assignment.pdf", topic="Assignment"):
    try:
        pdf = FPDF()
        pdf.add_page()

        # Title Page
        pdf.set_font("Arial", "B", size=18)
        pdf.cell(200, 15, "Academic Assignment", ln=True, align="C")
        pdf.set_font("Arial", "I", size=14)
        pdf.cell(200, 10, f"Topic: {topic}", ln=True, align="C")
        pdf.ln(15)

        # Add page number footer
        def footer():
            pdf.set_y(-15)
            pdf.set_font("Arial", "I", 8)
            pdf.cell(0, 10, f'Page {pdf.page_no()}', 0, 0, 'C')

        # Clean text (remove markdown symbols)
        safe_content = (
            content.replace("**", "")
                   .replace("#", "")
                   .replace("–", "-")
                   .replace("—", "-")
                   .replace("’", "'")
                   .replace("“", '"')
                   .replace("”", '"')
                   .replace("*", "")
        )

        # Split text into lines
        lines = safe_content.split("\n")

        pdf.set_font("Arial", size=12)
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Headings formatting
            if (line.lower().startswith("introduction") or
                line.lower().startswith("main body") or
                line.lower().startswith("conclusion") or
                line.lower().startswith("references") or
                line[0].isdigit()):
                pdf.set_font("Arial", "B", size=14)
                pdf.multi_cell(0, 10, line)
                pdf.ln(2)
                pdf.set_font("Arial", size=12)
            else:
                pdf.multi_cell(0, 8, line)
                pdf.ln(2)
        # Save PDF
        pdf.output(filename)
        return filename
    except Exception as e:
        return f"Error creating PDF: {e}"
