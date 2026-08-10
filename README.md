# Resume Screening Agent

An NLP-based Resume Screening Agent that automatically evaluates and ranks candidates against a Job Description (JD).

The system processes multiple PDF, DOCX, and TXT resumes, extracts candidate information, calculates skill-based and semantic similarity scores, generates grounded candidate reasoning, and exports ranked results as CSV and JSON.

---

## Features

- Resume text extraction from PDF, DOCX, and TXT files
- Candidate information extraction
- Job Description matching
- Explicit skill matching
- Semantic similarity using Sentence Transformers
- Combined candidate scoring
- Automatic candidate ranking
- Missing skill identification
- Candidate recommendation
- Grounded candidate reasoning
- Batch processing of multiple resumes
- CSV and JSON result generation

---

## System Architecture

```text
                    Job Description
                          |
                          v
                  +---------------+
                  | JD Processing |
                  +-------+-------+
                          |
                          v
Resume Files ---> Resume Parser
(PDF/DOCX/TXT)          |
                        v
                Candidate Extractor
                        |
                        v
              +---------------------+
              |                     |
              v                     v
        Keyword Matching    Semantic Similarity
              |                     |
              +----------+----------+
                         |
                         v
                 Final Score
                         |
                         v
                   Ranking Engine
                         |
                         v
                Candidate Reasoning
                         |
                         v
                +----------------+
                |                |
                v                v
              CSV              JSON
