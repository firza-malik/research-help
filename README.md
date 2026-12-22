# Research Help — AI-Powered Study Assistant

A Streamlit-based study and research assistant that brings topic explanations, academic paper discovery, assignment drafting, note management, and study planning into one interface. Gemini powers topic summaries and assignment generation.

## Features

- **Topic Summary:** Generate a short summary or a longer explanation for a study topic with Google Gemini.
- **Research Paper Finder:** Search for academic papers from arXiv, Semantic Scholar, and Crossref. Results include available title, authors, year, abstract/summary, source, and paper link.
- **Assignment Generator:** Draft an academic assignment from a topic and selected word limit, edit the generated text, and export it as a PDF.
- **Email Assignment:** Send a generated PDF attachment through Gmail SMTP using credentials supplied through environment variables.
- **Notes:** Save, view, download, and delete personal notes stored in a local SQLite database.
- **Smart Planner:** Add tasks and deadlines and view the remaining days in the current session.
- **Helper Bot:** Display the project's configured Chatbase chatbot in an embedded panel.

## Tech Stack

- Python
- Streamlit and Streamlit Option Menu
- Google Gemini API (`google-generativeai`)
- SQLite
- arXiv API, Semantic Scholar API, and Crossref API
- FPDF
- Gmail SMTP

## Project Structure

```text
research-help/
├── app.py                    # Streamlit application and navigation
├── assignment_generator.py   # Gemini assignment generation and PDF export
├── database.py               # SQLite notes operations
├── email_utils.py            # Email delivery with PDF attachment
├── google_ai.py              # Gemini topic summaries
├── research_paper_finder.py  # Academic paper search integrations
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variable template
└── .gitignore                # Excludes local secrets and generated files
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/firza-malik/research-help.git
cd research-help
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and add your own credentials:

```cmd
copy .env.example .env
```

Required for Gemini-powered features:
- `GEMINI_API_KEY` — Google Gemini API key.

Required only if you want to send assignment emails:
- `EMAIL_USER` — Gmail address used as the sender.
- `EMAIL_PASS` — Gmail App Password (not your normal Gmail password).

Never commit your real `.env` file or share API keys and email credentials publicly.

### 5. Run the app

```bash
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## Data and Configuration Notes

- Notes are stored locally in `notes.db`, which is created automatically when the app starts. The database is intentionally excluded from version control.
- The Smart Planner currently keeps tasks in Streamlit session state; tasks are not persisted after the session ends.
- Research-paper lookup uses public APIs and requires an internet connection.
- Email sending requires valid Gmail SMTP credentials and an App Password with the appropriate account settings.
- The Helper Bot panel uses a configured Chatbase agent ID in `app.py`.

## Security

- Store credentials in your local `.env` file. Do not paste secrets into source code, README files, screenshots, or public issues.
- If a credential is ever exposed publicly, revoke or rotate it immediately.
- Review generated AI text before submitting or sharing it. AI-generated references and academic content should be independently checked.
- This project is an educational productivity tool, not a substitute for academic review or verification.

## Current Scope

This repository documents the functionality implemented in the current source code. Some features depend on third-party services, API availability, account configuration, and network access.

## Author

**Firza Malik**  
[GitHub](https://github.com/firza-malik) · [LinkedIn](https://www.linkedin.com/in/firza-malik-7792812a1/) · [Email](mailto:firzamalik10@gmail.com)

---

If you find this project useful, feel free to star the repository.