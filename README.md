# Good Guys Service — Bilingual Business Website (Showcase)

A production-style **bilingual (EN/ES)** service website for a local business. Built to be clean, fast, and easy to navigate with a working quote/contact flow. This repo is a **showcase** of my web development work (design, structure, and form wiring) and runs locally with Flask.

> **Note:** This is a portfolio demo. Any live deployment and email notifications are handled by the client separately; no client email or private data is included here.

## Highlights
- **Bilingual UX:** English & Spanish pages with matching content and routes  
- **Clear IA:** Home, Services, About, Privacy, Contact, Thank-You (plus full Spanish equivalents)  
- **Working Forms:** Contact/quote forms post to Flask and save submissions to CSV (local only)  
- **Media Ready:** Supports hero images and videos, with responsive layout  
- **Pixel Match:** Preserves the original static site’s **styles, colors, spacing, and content**

## Tech Stack
- **Frontend:** HTML, CSS (custom stylesheet), responsive layout
- **Backend:** Python **Flask** (simple route controller + CSV writes)
- **Storage (local demo):** CSV files in `instance/` (auto-created)
- **No external DB or secrets** required to run locally

## How to Run Locally
```bash
# 1) Setup
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run
export FLASK_APP=app.py        # PowerShell: $env:FLASK_APP="app.py"
flask run

# App at:
# http://127.0.0.1:5000
```

**Forms:**  
- English form posts to `/thank-you` → renders `templates/thank_you.html` and logs to `instance/submissions_en.csv`  
- Spanish form posts to `/es/gracias` → renders `templates/es/gracias.html` and logs to `instance/submissions_es.csv`

## Project Structure
```
.
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html, about.html, services.html, contact.html, privacy.html, thank_you.html
│   └── es/ (acerca.html, servicios.html, contacto.html, privacidad.html, gracias.html)
└── static/
    ├── styles.css
    ├── images/ (site images & posters)
    └── videos/ (optional hero/service videos)
```

## What I Did
- Converted a static bilingual site into a **Flask app** with matching routes (EN/ES)
- Implemented **form handling** with CSV storage (no external services needed for demo)
- Preserved original **styling and media** for a pixel-consistent result
- Wrote clear **run instructions** and organized the repository for review

## Notes (Portfolio Demo)
- No client email, keys, or private assets are stored in this repo.  
- CSV storage is for **local demonstration** only; production would use email delivery and/or a database.  
- If you’d like to see a hosted version, I can deploy a demo instance using temporary credentials.
