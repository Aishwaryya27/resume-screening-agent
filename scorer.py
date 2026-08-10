import re


def normalize_text(text: str) -> str:
    """Convert text to lowercase and normalize whitespace."""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text


def calculate_score(resume_text: str, jd_text: str) -> dict:
    """
    Calculate a resume score based on skills and requirements
    mentioned in the job description.
    """

    resume = normalize_text(resume_text)
    jd = normalize_text(jd_text)

    skills = [
        "python",
        "machine learning",
        "pandas",
        "numpy",
        "sql",
        "git",
        "scikit-learn",
        "tensorflow",
        "pytorch",
        "natural language processing",
        "data analysis",
        "rest apis",
    ]

    matched_skills = []
    missing_skills = []

    for skill in skills:
        if skill in jd:
            if skill in resume:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

    total_required = len(matched_skills) + len(missing_skills)

    if total_required == 0:
        score = 0
    else:
        score = round((len(matched_skills) / total_required) * 100, 2)

    if score >= 80:
        recommendation = "Strong Match"
    elif score >= 60:
        recommendation = "Good Match"
    elif score >= 40:
        recommendation = "Potential Match"
    else:
        recommendation = "Weak Match"

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendation": recommendation,
    }
