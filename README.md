# Smart Resume-to-Job Matching Assistant

## Project Overview
An AI-powered system designed to match
candidate resumes with relevant job opportunities.

## Week 1 - Repository Bootstrap

Created a reproducible synthetic dataset generator.

## Dataset Information

- 300 Synthetic Candidates
- 60 Job Postings
- 1,200 Application Outcomes

## Technologies

- Python
- FastAPI
- Scikit-learn
- Pydantic
- Pytest

## Setup Instructions

1. Clone the repository.
2. Install dependencies using:

pip install -r requirements.txt

3. Generate synthetic data:

python src/matcher/data_gen.py

4. Run tests:

pytest -v

## Reproducibility

The generator uses a fixed random seed (42)
to ensure reproducible datasets.
