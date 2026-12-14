<img width="1312" height="625" alt="image" src="https://github.com/user-attachments/assets/d25a0582-4ace-4a5b-948e-7c9c1d007f14" />
# Engineering RFC: Smart Resume-to-Job Matching Assistant

**Project:** Smart Resume-to-Job Matching Assistant  
**Week:** 1 – Task 2  
**Author:** Muhammad Yaqoob  
**Status:** Proposed

## 1. Problem Statement

Employers and job seekers often do not understand why an applicant receives a particular job-match score. A simple score such as 64% does not explain which skills match or which skills are missing.

This project will develop an explainable resume-to-job matching system that compares candidate skills and experience with job requirements. The system will provide a score along with clear explanations.

The system should support approximately 50,000 candidates and 5,000 active job descriptions.

## 2. Two-Stage Matching Architecture

The system will use two stages to make matching fast and explainable.

### Stage 1: Candidate Retrieval

The first stage will quickly identify the most relevant candidates for a job.

- Use an inverted skill index to find candidates with relevant skills.
- Normalize skill names using a canonical skill taxonomy.
- Optionally use vector search to improve retrieval.
- Retrieve the top 100 relevant candidates for the next stage.
- Target latency: under 25 milliseconds.

### Stage 2: Explainable Re-Ranking

The second stage will calculate a detailed match score for the retrieved candidates.

The score will range from 0 to 100.

Proposed scoring weights:

| Component | Weight |
|---|---:|
| Required skills | 50% |
| Preferred skills | 20% |
| Relevant experience | 15% |
| Semantic similarity | 15% |
| **Total** | **100%** |

The system will also identify matched skills and missing required skills.

Target latency: under 125 milliseconds.

These latency values are engineering targets and will be verified through performance testing.

## 3. Canonical Skill Taxonomy

Different spellings and aliases can represent the same skill. The system will normalize them into canonical names.

| Skill Alias | Canonical Skill |
|---|---|
| Python3, python | python |
| JS, JavaScript | javascript |
| NodeJS, Node.js | node.js |
| Vue3, Vue.js | vue |
| sklearn, scikit-learn | scikit-learn |
| Postgres, PostgreSQL | postgresql |
| ML, Machine Learning | machine-learning |
| PowerBI, Power BI | power-bi |
| TensorFlow | tensorflow |
| NumPy, numpy | numpy |

The system will separate job skills into two categories:

- **Mandatory skills:** Skills required for the job.
- **Nice-to-have skills:** Additional skills that improve a candidate's match score but are not compulsory.

Missing mandatory skills will be clearly shown to the user.

## 4. Explainable API Response

The Week 3 FastAPI endpoint will return a structured JSON response.

Example:

```json
{
  "candidate_id": "C001",
  "job_id": "J001",
  "score": 82,
  "matched_required": ["python", "sql", "pandas"],
  "missing_required": ["machine-learning"],
  "score_breakdown": {
    "required_skills": 45,
    "preferred_skills": 16,
    "experience": 10,
    "semantic_similarity": 11
  },
  "model_version": "resume-matcher-v1.0",
  "upskilling_tip": "Learn machine learning fundamentals and practice using scikit-learn."
}
```

The score represents a matching index, not the probability of getting hired.

The API will include:

- `score`: Overall match score.
- `matched_required`: Required skills the candidate has.
- `missing_required`: Required skills the candidate lacks.
- `score_breakdown`: Contribution of each scoring component.
- `model_version`: Version of the matching system.
- `upskilling_tip`: A suggestion for improving relevant skills.

## 5. Data Leakage Prevention and Fairness

To evaluate the system fairly, data will be divided chronologically:

| Dataset | Time Period | Purpose |
|---|---|---|
| Training | January–April | Train the model |
| Validation | May | Tune and validate the model |
| Testing | June | Final evaluation |

Preprocessing and model fitting will use training data only. Future information must not leak into earlier training data.

The matching score will not use:

- Gender
- Age
- City-based stereotypes
- University name or reputation

The system will focus on job-related skills, relevant experience, and qualifications.

The score will support human decision-making and will not automatically reject candidates.

## 6. Embedding Model Failure and Fallback

If the embedding model becomes unavailable or fails, the system will continue using:

- The canonical skill taxonomy.
- The inverted skill index.
- Keyword-based similarity.

The system will log the embedding failure and continue providing explainable matching results.

This fallback will help maintain basic functionality even when the embedding service is unavailable.

## 7. Conclusion

The proposed Smart Resume-to-Job Matching Assistant will use a two-stage architecture to provide fast, explainable, and fair candidate matching.

By combining skill normalization, weighted scoring, chronological evaluation, and fallback mechanisms, the system will provide understandable results for employers and job seekers.

The architecture will be implemented and tested incrementally during the internship.
