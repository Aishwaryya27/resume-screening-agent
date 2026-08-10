import re


KNOWN_SKILLS = [
    "Python",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "SQL",
    "Git",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Natural Language Processing",
    "Data Analysis",
    "REST APIs",
]


def extract_name(text: str) -> str:
    """Extract the candidate name from the beginning of the resume."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if not lines:
        return "Unknown"

    return lines[0]


def extract_email(text: str) -> str:
    """Extract an email address."""
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text,
    )

    return match.group(0) if match else "Not provided"


def extract_skills(text: str) -> list[str]:
    """Find known technical skills mentioned in the resume."""
    text_lower = text.lower()

    found = []

    for skill in KNOWN_SKILLS:
        if skill.lower() in text_lower:
            found.append(skill)

    return found


def extract_section(text: str, section_name: str) -> str:
    """Extract text belonging to a named resume section."""

    pattern = rf"{section_name}\s*:\s*(.*?)(?=\n[A-Za-z][A-Za-z ]*\s*:|$)"

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL,
    )

    if match:
        return match.group(1).strip()

    return "Not provided"


def extract_candidate_info(text: str) -> dict:
    """Convert raw resume text into structured candidate information."""

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "skills": extract_skills(text),
        "education": extract_section(text, "Education"),
        "experience": extract_section(text, "Experience"),
        "projects": extract_section(text, "Projects"),
        "certifications": extract_section(text, "Certifications"),
    }
