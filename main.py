import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

# Import custom modules
from utils.pdf_reader import extract_text_from_pdf
from models.skill_matcher import calculate_match_percentage, analyze_skills
from models.ats_score import generate_ats_score
from models.suggestions import generate_suggestions

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_flask_session'

# Configure upload folder
UPLOAD_FOLDER = os.path.join('static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # Limit uploads to 5MB

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Render the main upload page."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Handle form submission, process resume, and show results."""
    # 1. Validate the file upload
    if 'resume' not in request.files:
        flash('No file part uploaded.', 'error')
        return redirect(url_for('index'))
        
    file = request.files['resume']
    jd_text = request.form.get('jd_text', '').strip()

    if file.filename == '':
        flash('No selected file. Please upload a PDF resume.', 'error')
        return redirect(url_for('index'))

    if not jd_text:
        flash('Job description is required to perform analysis.', 'error')
        return redirect(url_for('index'))

    if file and allowed_file(file.filename):
        # 2. Save the uploaded file securely
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # 3. Extract text from the PDF
        resume_text = extract_text_from_pdf(filepath)
        
        # Clean up the file after extraction to save storage
        if os.path.exists(filepath):
            os.remove(filepath)

        if not resume_text:
            flash('Failed to extract text. Ensure the PDF is not scanned or encrypted.', 'error')
            return redirect(url_for('index'))

        # 4. Perform Analysis
        match_percentage = calculate_match_percentage(resume_text, jd_text)
        matched_skills, missing_skills = analyze_skills(resume_text, jd_text)
        ats_score = generate_ats_score(match_percentage, matched_skills, missing_skills, resume_text)
        suggestions = generate_suggestions(ats_score, missing_skills, resume_text)

        # 5. Render results dashboard
        return render_template('result.html',
                               match_percentage=match_percentage,
                               ats_score=ats_score,
                               matched_skills=matched_skills,
                               missing_skills=missing_skills,
                               suggestions=suggestions)
    else:
        flash('Invalid file format. Only PDF files are supported.', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    # Run the Flask development server
    app.run(debug=True)