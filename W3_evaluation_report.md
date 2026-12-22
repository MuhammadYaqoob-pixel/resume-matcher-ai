# Week 3 - Hybrid Matcher Evaluation

## Dataset
- Reviewed candidate-job pairs: 300
- Relevance scale: 0-3
- Relevant threshold: 2

## Evaluation Results

| Method         |   Precision@5 |   NDCG@10 |
|:---------------|--------------:|----------:|
| baseline_score |             0 |         0 |
| hybrid_score   |             0 |         0 |

## Methods
1. Baseline: Keyword overlap
2. Hybrid: Mandatory skills, preferred skills,
   TF-IDF cosine similarity and experience alignment.

## Limitations
- Evaluation uses a reviewed sample of 300 pairs.
- Results may not represent all 18,000 candidate-job pairs.
- Human relevance labels are used as ground truth.

## Conclusion
The comparison evaluates the ranking performance
of the baseline and hybrid approaches.
