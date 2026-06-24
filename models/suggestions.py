def generate_suggestions(ats_score, missing_skills, resume_text):
    """
    Generates actionable feedback to improve the resume based on the analysis.
    """
    suggestions = []
    word_count = len(resume_text.split())
    
    # 1. Content length suggestions
    if word_count < 250:
        suggestions.append("Your resume is brief. Expand on your academic projects, internships, and quantitative achievements.")
    elif word_count > 800:
        suggestions.append("Your resume is quite long. Consider condensing it to keep it concise and focused on relevant experiences.")

    # 2. Missing skills suggestions
    if missing_skills:
        top_missing = ", ".join(missing_skills[:4]) # Show up to 4 missing skills
        suggestions.append(f"The job description emphasizes skills you are missing: {top_missing.title()}. Consider updating your resume if you have these skills, or acquiring them.")

    # 3. Overall ATS score suggestions
    if ats_score < 60:
        suggestions.append("Your overall match is low. Try adopting the exact terminology and keywords used in the job description.")
        suggestions.append("Ensure your resume format is standard (no complex tables or graphics) so ATS systems can read it properly.")
    elif 60 <= ats_score < 80:
        suggestions.append("Good start! You can improve your score by quantifying your achievements (e.g., 'reduced load time by 20%').")
    else:
        suggestions.append("Excellent match! Your resume aligns highly with this role. Ensure your contact details and portfolio links are prominent.")

    return suggestions