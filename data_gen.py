
import random
import json
from pathlib import Path
from datetime import datetime, timedelta


CITIES = ["Karachi", "Lahore", "Islamabad", "Hyderabad"]

SKILLS = [
    "Python", "python ", "SQL", "Excel",
    "Pandas", "Machine Learning", "Node.js",
    "NodeJS", "FastAPI", "Scikit-learn",
    "Power BI", "NumPy"
]

JOB_TITLES = [
    "Data Analyst",
    "ML Engineer",
    "Python Developer",
    "AI Engineer",
    "Business Analyst",
    "Data Scientist"
]


def generate_dataset(seed=42):

    rng = random.Random(seed)

    # Generate 300 candidates
    candidates = []

    for i in range(300):

        skills = rng.sample(SKILLS, k=rng.randint(2, 5))
        experience = rng.choice([0, 0, 0, 1, 2, 3, 4, 5, 6])

        candidate = {
            "candidate_id": f"C{i+1:03d}",
            "city": rng.choice(CITIES),
            "years_exp": experience,
            "raw_skills": skills,
            "resume_text": (
                f"Candidate has {experience} years "
                f"of experience. Skills: {', '.join(skills)}"
            )
        }

        candidates.append(candidate)

    # Generate 60 jobs
    jobs = []

    start_date = datetime(2026, 1, 1)

    for i in range(60):

        job = {
            "job_id": f"J{i+1:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": rng.sample(SKILLS, 3),
            "preferred_skills": rng.sample(SKILLS, 2),
            "created_at": (
                start_date + timedelta(days=rng.randint(0, 179))
            ).isoformat()
        }

        jobs.append(job)

    # Generate 1,200 application outcomes
    outcomes = []

    all_pairs = [
        (c["candidate_id"], j["job_id"])
        for c in candidates
        for j in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate_id, job_id in selected_pairs:

        outcome = {
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": (
                start_date + timedelta(days=rng.randint(0, 179))
            ).isoformat(),
            "shortlisted": rng.choice([0, 1])
        }

        outcomes.append(outcome)

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def save_jsonl(records, filepath):

    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with filepath.open("w", encoding="utf-8", newline="\n") as file:

        for record in records:

            line = json.dumps(
                record,
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":")
            )

            file.write(line + "\n")


if __name__ == "__main__":

    dataset = generate_dataset(seed=42)

    project_root = Path(__file__).resolve().parents[2]
    output_folder = project_root / "data" / "synthetic"

    save_jsonl(
        dataset["candidates"],
        output_folder / "candidates.jsonl"
    )

    save_jsonl(
        dataset["jobs"],
        output_folder / "jobs.jsonl"
    )

    save_jsonl(
        dataset["outcomes"],
        output_folder / "outcomes.jsonl"
    )

    print("Dataset generated successfully!")
    print("Candidates:", len(dataset["candidates"]))
    print("Jobs:", len(dataset["jobs"]))
    print("Outcomes:", len(dataset["outcomes"]))

