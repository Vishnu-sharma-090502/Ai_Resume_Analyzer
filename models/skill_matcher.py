from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.text_processor import clean_text

# A predefined list of common technical skills for CS students
# In a real-world app, this could be loaded from a database or a large JSON file.
COMMON_SKILLS = [
    "python", "java", "c++", "c#", "c", "javascript", "html", "css", 
    "react", "angular", "vue", "node", "nodejs", "express",
    "sql", "mysql", "postgresql", "mongodb", "sqlite",
    "flask", "django", "spring", "dotnet",
    "git", "github", "docker", "kubernetes", "aws", "azure", "gcp",
    "machine learning", "deep learning", "nlp", "data structures", 
    "algorithms", "linux", "bash", "agile", "scrum"
]

def calculate_match_percentage(resume_text, jd_text):
    """
    Calculates semantic similarity between the Resume and Job Description
    using TF-IDF Vectorization and Cosine Similarity.
    """
    resume_clean = clean_text(resume_text)
    jd_clean = clean_text(jd_text)

    if not resume_clean or not jd_clean:
        return 0.0

    # Convert text into TF-IDF numerical vectors
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([jd_clean, resume_clean])
    
    # Calculate Cosine Similarity between JD (index 0) and Resume (index 1)
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    
    return round(similarity * 100, 2)

def extract_skills(text):
    """
    Extracts predefined skills from the given text.
    """
    text_clean = clean_text(text)
    # Find skills that exist in the text (either as exact words or substrings for multi-word skills)
    found_skills = [skill for skill in COMMON_SKILLS if skill in text_clean.split() or skill in text_clean]
    return list(set(found_skills))

def analyze_skills(resume_text, jd_text):
    """
    Compares skills in Resume with skills required in the Job Description.
    """
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    # Determine matched and missing skills based on JD requirements
    matched_skills = [skill for skill in jd_skills if skill in resume_skills]
    missing_skills = [skill for skill in jd_skills if skill not in resume_skills]

    return matched_skills, missing_skills