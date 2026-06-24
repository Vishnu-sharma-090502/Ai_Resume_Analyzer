# 🚀 AI Resume Analyzer

An intelligent ATS (Applicant Tracking System) Resume Analyzer built with Python and Flask that evaluates resumes against job descriptions using Natural Language Processing (NLP). The application calculates ATS scores, extracts skills, identifies skill gaps, and provides actionable recommendations to improve resume effectiveness.

---

## 📌 Features

✅ PDF Resume Parsing using PyMuPDF

✅ ATS Score Calculation (0–100)

✅ NLP-Based Resume & Job Description Matching

✅ Technical Skill Extraction

✅ Missing Skill Detection

✅ Resume Improvement Suggestions

✅ Interactive Analytics Dashboard

✅ Responsive and Modern UI

✅ Fast & Lightweight Flask Backend

---

## 🖼️ Project Demo

### Resume Analysis Dashboard

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/f32145f3-d7d2-4996-ab21-cb7614bd9a22" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/801adb3d-e804-4ee3-b7c9-2500a7ecd90d" />

---

## 🛠️ Tech Stack

### Backend

* Python
* Flask

### NLP & Data Processing

* Scikit-learn
* TF-IDF Vectorization
* Cosine Similarity
* Pandas
* NumPy

### PDF Processing

* PyMuPDF (fitz)

### Frontend

* HTML5
* CSS3
* JavaScript

### Tools

* Git
* GitHub
* VS Code

---

## 📂 Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── ats_score.py
│   ├── skill_matcher.py
│   └── suggestions.py
│
├── utils/
│   ├── pdf_reader.py
│   └── text_processor.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── uploads/
│
└── screenshots/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Vishnu-sharma-090502/Ai_Resume_Analyzer.git

cd Ai_Resume_Analyzer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

Upload a resume, paste a job description, and receive instant ATS insights.

---

## 🔍 How It Works

1. Upload Resume (PDF)
2. Extract Resume Text
3. Parse Job Description
4. Apply TF-IDF Vectorization
5. Calculate Cosine Similarity
6. Extract Skills
7. Detect Missing Skills
8. Generate ATS Score
9. Display Recommendations

---

## 📈 Key Highlights

* Automated Resume Screening
* ATS Compatibility Analysis
* NLP-Based Matching Engine
* Skill Gap Identification
* Recruiter-Friendly Reports
* Real-Time Analysis

---

## 🚀 Future Enhancements

* User Authentication
* Resume History Tracking
* SQLite/PostgreSQL Integration
* DOCX Resume Support
* Advanced NLP with spaCy
* AI-Powered Resume Recommendations
* Export Reports as PDF

---

## 👨‍💻 Author

**Vishnu Sharma**

📧 [Vishnusharma090502@gmail.com](mailto:Vishnusharma090502@gmail.com)

🔗 LinkedIn: https://www.linkedin.com/in/vishnu-sharma090502/

🔗 GitHub: https://github.com/Vishnu-sharma-090502

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
