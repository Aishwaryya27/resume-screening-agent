from embeddings import calculate_semantic_similarity
from scorer import calculate_score


def calculate_final_score(resume_text: str, jd_text: str) -> dict:
    """Combine keyword matching and semantic similarity."""

    keyword_result = calculate_score(resume_text, jd_text)

    semantic_score = calculate_semantic_similarity(
        resume_text,
        jd_text
    )

    final_score = round(
        (0.40 * keyword_result["score"])
        + (0.60 * semantic_score),
        2
    )

    if final_score >= 80:
        recommendation = "Strong Match"
    elif final_score >= 65:
        recommendation = "Good Match"
    elif final_score >= 50:
        recommendation = "Potential Match"
    else:
        recommendation = "Weak Match"

    return {
        "final_score": final_score,
        "keyword_score": keyword_result["score"],
        "semantic_score": semantic_score,
        "matched_skills": keyword_result["matched_skills"],
        "missing_skills": keyword_result["missing_skills"],
        "recommendation": recommendation,
    }
