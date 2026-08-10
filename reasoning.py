def generate_candidate_reasoning(candidate: dict) -> dict:
    """Generate a grounded explanation using candidate evidence."""

    matched_skills = candidate.get("matched_skills", [])
    missing_skills = candidate.get("missing_skills", [])
    score = candidate.get("final_score", 0)

    strengths = []

    if matched_skills:
        strengths.append(
            "Strong match for: " + ", ".join(matched_skills)
        )

    experience = candidate.get("experience", "")
    if experience and experience != "Not provided":
        strengths.append(
            "Relevant experience is listed on the resume."
        )

    education = candidate.get("education", "")
    if education and education != "Not provided":
        strengths.append(
            "Relevant educational background is provided."
        )

    if score >= 80:
        summary = "Strong candidate with a high overall match."
    elif score >= 65:
        summary = (
            "Good candidate with strong alignment to the job "
            "requirements."
        )
    elif score >= 50:
        summary = (
            "Potential candidate who meets several important "
            "requirements."
        )
    else:
        summary = (
            "Lower match because several important requirements "
            "are missing."
        )

    return {
        "summary": summary,
        "strengths": strengths,
        "skill_gaps": missing_skills,
    }
