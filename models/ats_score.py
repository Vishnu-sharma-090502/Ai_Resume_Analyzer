def generate_ats_score(match_percentage, matched_skills, missing_skills, resume_text):
    """
    Calculates an overall ATS (Applicant Tracking System) score out of 100
    based on keyword matches, skill alignments, and text volume.
    """
    score = 0
    
    # 1. Similarity Match Contribution (Up to 40 points)
    score += match_percentage * 0.40
    
    # 2. Hard Skills Match Contribution (Up to 40 points)
    total_required_skills = len(matched_skills) + len(missing_skills)
    if total_required_skills > 0:
        skill_ratio = len(matched_skills) / total_required_skills
        score += (skill_ratio * 100) * 0.40
    else:
        # If JD didn't yield specific technical skills, default the score to 30 to not penalize heavily
        score += 30 
        
    # 3. Resume Format / Content Volume Contribution (Up to 20 points)
    # A standard resume usually has between 250 and 800 words.
    word_count = len(resume_text.split())
    if 250 <= word_count <= 800:
        score += 20
    elif word_count > 800:
        score += 15  # Slightly penalized for being potentially too verbose
    else:
        score += 10  # Penalized for being too short (might lack details)
        
    # Ensure the score stays within 0-100 bounds
    final_score = min(max(score, 0), 100)
    
    return round(final_score, 1)