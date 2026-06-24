AI Resume Analyzer

Project Overview

The AI Resume Analyzer is a comprehensive web-based application built with Python and Flask. It acts as an automated tool to evaluate a candidate's resume (PDF) against a specific Job Description (JD). By leveraging Natural Language Processing (NLP) techniques like TF-IDF and Cosine Similarity, the application provides an ATS (Applicant Tracking System) score, detects technical skills, identifies missing skills, and provides actionable suggestions for resume improvement.

This project is highly suitable for Computer Science freshers looking to showcase backend logic, text processing, and full-stack integration without relying on complex, external cloud APIs.

Features

PDF Extraction: Reads and parses text directly from uploaded PDF resumes.

ATS Score Generation: Calculates an overall match score out of 100 based on similarity and skill alignment.

Skill Extraction: Matches extracted text against a pre-defined database of critical technical skills.

Missing Skills Detection: Compares candidate skills against job requirements and highlights skill gaps.

Smart Suggestions: Provides rule-based recommendations on resume length, keywords, and format to improve hiring chances.

Professional Dashboard: An intuitive, responsive UI with visual score indicators and downloadable reports.

Technologies Used

Backend: Python 3, Flask framework

Data Processing: Pandas, NumPy

Machine Learning (NLP): Scikit-learn (TF-IDF Vectorizer, Cosine Similarity)

PDF Processing: PyMuPDF (fitz)

Frontend: HTML5, CSS3, JavaScript (Vanilla)

Folder Structure

AI_Resume_Analyzer/
│
├── app.py                   # Main Flask application logic & routing
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
│
├── models/
│   ├── ats_score.py         # Algorithm for calculating final ATS score
│   ├── skill_matcher.py     # NLP logic for similarity and skill detection
│   └── suggestions.py       # Rule-based engine for resume feedback
│
├── utils/
│   ├── pdf_reader.py        # PyMuPDF integration for text extraction
│   └── text_processor.py    # Text cleaning and normalization helpers
│
├── templates/
│   ├── index.html           # Landing page with upload forms
│   └── result.html          # Dashboard for visualizing analysis results
│
├── static/
│   ├── css/
│   │   └── style.css        # Custom responsive styling
│   │
│   ├── js/
│   │   └── script.js        # Form validation and dynamic UI elements
│   │
│   └── uploads/             # Temporary folder for PDF storage
│
└── screenshots/             # Folder for saving project images (empty initially)


Installation Steps

Clone the Repository
Download or clone this folder to your local machine.

Create a Virtual Environment (Recommended)
Open your terminal in the project directory and run:

python -m venv venv


Activate the environment:

On Windows: venv\Scripts\activate

On Mac/Linux: source venv/bin/activate

Install Dependencies

pip install -r requirements.txt


How to Run

Ensure your terminal is in the AI_Resume_Analyzer folder and the virtual environment is active.

Run the application:

python app.py


Open your browser and navigate to: http://127.0.0.1:5000

Upload a PDF resume, paste a job description, and click "Analyze Resume".

Future Enhancements

: ![alt text](screenshots/Home_Page.png),![alt text](<screenshots/Home_Page_1.png>)

Integrate a database (SQLite/PostgreSQL) to save analysis history.

Implement more advanced Named Entity Recognition (NER) using spaCy for deeper skill extraction.

Support DOCX file uploads alongside PDFs.

Add user authentication for personalized dashboards.