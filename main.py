from pathlib import Path
import csv
import json

from parser import extract_resume_text
from extractor import extract_candidate_info
from ranker import calculate_final_score
from reasoning import generate_candidate_reasoning


RESUME_DIRECTORY = Path("data/resumes")
JOB_DESCRIPTION_PATH = Path("data/jd/junior_ai_engineer.txt")
OUTPUT_DIRECTORY = Path("outputs")


def load_job_description() -> str:
    """Load the job description."""
    return JOB_DESCRIPTION_PATH.read_text(encoding="utf-8")


def screen_resumes() -> list[dict]:
    """Screen all resumes and return ranked candidate results."""

    jd_text = load_job_description()
    results = []

    resume_files = sorted(
        file
        for file in RESUME_DIRECTORY.iterdir()
        if file.suffix.lower() in {".pdf", ".docx", ".txt"}
    )

    print(f"\nFound {len(resume_files)} resumes.")
    print("Screening candidates...\n")

    for resume_file in resume_files:
        try:
            resume_text = extract_resume_text(str(resume_file))

            candidate_info = extract_candidate_info(resume_text)

            score_result = calculate_final_score(
                resume_text,
                jd_text,
            )

            candidate = {
                "resume": resume_file.name,
                **candidate_info,
                **score_result,
            }

            candidate["reasoning"] = generate_candidate_reasoning(
                candidate
            )

            results.append(candidate)

            print(
                f"Processed: {resume_file.name} "
                f"→ {score_result['final_score']}%"
            )

        except Exception as error:
            print(
                f"Error processing {resume_file.name}: {error}"
            )

    results.sort(
        key=lambda candidate: candidate["final_score"],
        reverse=True,
    )

    return results


def save_json(results: list[dict]) -> None:
    """Save screening results as JSON."""

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)

    output_path = OUTPUT_DIRECTORY / "screening_results.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print(f"\nJSON saved to: {output_path}")


def save_csv(results: list[dict]) -> None:
    """Save screening results as CSV."""

    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)

    output_path = OUTPUT_DIRECTORY / "screening_results.csv"

    fieldnames = [
        "rank",
        "name",
        "email",
        "resume",
        "final_score",
        "keyword_score",
        "semantic_score",
        "recommendation",
        "matched_skills",
        "missing_skills",
        "reasoning",
        "education",
        "experience",
    ]

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()

        for rank, candidate in enumerate(results, start=1):
            reasoning = candidate["reasoning"]

            writer.writerow(
                {
                    "rank": rank,
                    "name": candidate["name"],
                    "email": candidate["email"],
                    "resume": candidate["resume"],
                    "final_score": candidate["final_score"],
                    "keyword_score": candidate["keyword_score"],
                    "semantic_score": candidate["semantic_score"],
                    "recommendation": candidate["recommendation"],
                    "matched_skills": ", ".join(
                        candidate["matched_skills"]
                    ),
                    "missing_skills": ", ".join(
                        candidate["missing_skills"]
                    ),
                    "reasoning": reasoning["summary"],
                    "education": candidate["education"],
                    "experience": candidate["experience"],
                }
            )

    print(f"CSV saved to: {output_path}")


def display_results(results: list[dict]) -> None:
    """Display ranked candidates."""

    print("\n" + "=" * 70)
    print("FINAL RESUME SCREENING RESULTS")
    print("=" * 70)

    for position, candidate in enumerate(results, start=1):

        print(
            f"\n{position}. {candidate['name']}"
            f" — {candidate['final_score']}%"
        )

        print(f"   Resume: {candidate['resume']}")
        print(f"   Recommendation: {candidate['recommendation']}")
        print(f"   Semantic Score: {candidate['semantic_score']}%")
        print(f"   Keyword Score: {candidate['keyword_score']}%")

        print(
            "   Matched Skills: "
            + ", ".join(candidate["matched_skills"])
        )

        print(
            "   Missing Skills: "
            + ", ".join(candidate["missing_skills"])
        )

        print(
            "   Reason: "
            + candidate["reasoning"]["summary"]
        )


if __name__ == "__main__":
    ranked_results = screen_resumes()

    display_results(ranked_results)

    save_json(ranked_results)

    save_csv(ranked_results)
    
