# AI Resume Matcher

An AI-powered resume matching application built with Python, Groq LLM and Pydantic. The application extracts information from PDF and DOCX resumes, parses resumes and job descriptions into structured data, and evaluates candidate suitability against job requirements.

The project focuses on building a modular, explainable and reliable AI-powered recruitment tool, following software engineering best practices.

## Features

### Implemented

- Extract text from PDF and DOCX documents.
- Parse resumes using Groq LLM and structured outputs.
- Parse job descriptions using Groq LLM and structured outputs.
- Validate extracted information using Pydantic models.
- Process multiple resumes against a single job description.
- Generate structured candidate match results.
- Normalize skill names to handle differences in casing and formatting.
- Expand compound skills into individual skills for more consistent comparison.
- Identify exact skill matches using normalized skill representations.
- Rank candidates based on generated match scores.

### Currently in Development

- Deterministic skill matching and scoring.
- Evidence-based matching across skills, experience and education.
- Improved candidate evaluation and explainability.
- More comprehensive automated testing.
- Better handling of ambiguous and incomplete resume information.

## Project Structure

```text
AI-Resume-Matcher/
│
├── main.py
├── config.py
├── pyproject.toml
├── uv.lock
├── .env
├── .gitignore
├── README.md
│
├── models/
│   ├── resume.py
│   ├── job.py
│   └── match.py
│
├── services/
│   ├── extractor.py
│   ├── resume_parser.py
│   ├── job_parser.py
│   ├── matcher.py
│   └── skill_normalizer.py
│
├── resumes/
├── output/
│
├── test_match_model.py
└── test_skill_normalizer.py
```

## Application Workflow

```text
             Resume PDF / DOCX
                     |
                     v
              Text Extraction
                     |
                     v
              Resume Parser
                  (LLM)
                     |
                     v
             Resume Pydantic Model
                     |
                     |
Job Description ----+----> Job Parser
                              (LLM)
                                 |
                                 v
                         Job Pydantic Model
                                 |
                                 v
                         Skill Normalization
                                 |
                                 v
                         Skill Expansion
                                 |
                                 v
                         Skill Comparison
                                 |
                                 v
                         LLM Evaluation
                                 |
                                 v
                          MatchResult
                                 |
                                 v
                       Candidate Ranking
```

## Data Models

The application uses Pydantic to represent extracted information and validate structured LLM responses.

### Resume

The resume model represents information such as:

- Candidate name and contact information.
- Technical skills.
- Total experience.
- Work experience.
- Education.
- Projects.
- Certifications.

### Job Description

The job model represents:

- Job role.
- Required skills.
- Preferred skills.
- Minimum experience.
- Education requirements.
- Responsibilities.

### Match Result

The `MatchResult` model provides an explicit structure for candidate evaluation:

| Field | Description |
|---|---|
| `candidate_name` | Candidate's name |
| `score` | Overall match score (0–100) |
| `matching_skills` | Skills identified as matching |
| `missing_required_skills` | Required skills not identified |
| `missing_preferred_skills` | Preferred skills not identified |
| `experience_requirement_met` | Whether the experience requirement is met |
| `education_requirement_met` | Whether the education requirement is met |
| `verdict` | Overall candidate evaluation |

## Skill Normalization

The project includes a dedicated skill normalization module at `services/skill_normalizer.py`.

Its purpose is to standardize skill representations before comparing job requirements with candidate skills.

For example:

| Original representation | Normalized representation |
|---|---|
| `DSA` | `data structures and algorithms` |
| `Data Structure and Algorithm` | `data structures and algorithms` |
| `OS` | `operating systems` |
| `OOPs` | `object-oriented programming` |
| `JavaScript` | `javascript` |

The module also expands certain compound requirements into atomic skills.

For example:

```python
expand_skill("DSA")

# ['data structures', 'algorithms']

expand_skill("C/C++")

# ['c', 'c++']
```

This allows the matcher to identify relationships between differently represented skills.

The current implementation uses rule-based normalization and exact matching of normalized representations. More advanced contextual and semantic matching is planned.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core application |
| uv | Dependency and environment management |
| Groq API | LLM integration |
| Pydantic | Data validation and structured models |
| pypdf | PDF text extraction |
| python-docx | DOCX text extraction |
| python-dotenv | Environment variable management |

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd AI-Resume-Matcher
```

### 2. Create the virtual environment

```bash
uv venv
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key
```

### 5. Add input documents

- Place candidate resumes (PDF or DOCX) in the `resumes/` directory.
- Place the job description in the configured JD input directory.

Keep personal resumes, job descriptions and API credentials out of version control.

### 6. Run the application

```bash
uv run python main.py
```

## Testing

The project currently includes basic tests for its Pydantic match model and skill normalization functionality.

Run the current test scripts with:

```bash
uv run python test_match_model.py
uv run python test_skill_normalizer.py
```

The testing structure will eventually be migrated to a dedicated `tests/` directory with pytest and automated unit and integration tests.

## Roadmap

### Phase 1 — Document Extraction

- [x] PDF text extraction
- [x] DOCX text extraction

### Phase 2 — Structured Data Extraction

- [x] Resume parsing
- [x] Job description parsing
- [x] Pydantic data models
- [x] Groq structured outputs

### Phase 3 — Initial Matching System

- [x] Resume vs. job comparison
- [x] Match result model
- [x] Basic candidate scoring
- [x] Skill normalization
- [x] Compound skill expansion
- [x] Basic candidate ranking

### Phase 4 — Reliable Matching Engine

- [ ] Deterministic skill matching
- [ ] Required and preferred skill evaluation
- [ ] Experience and education evaluation
- [ ] Evidence-based matching
- [ ] Transparent weighted scoring
- [ ] LLM-generated explanations grounded in matching evidence

### Phase 5 — Backend Development

- [ ] FastAPI REST API
- [ ] File upload and validation endpoints
- [ ] PostgreSQL integration
- [ ] SQLAlchemy ORM
- [ ] Alembic database migrations
- [ ] Persistent candidate and job records

### Phase 6 — Frontend Development

- [ ] React and TypeScript
- [ ] Resume upload interface
- [ ] Job description management
- [ ] Candidate ranking dashboard
- [ ] Individual candidate analysis
- [ ] Candidate comparison
- [ ] Report generation

### Phase 7 — Production Readiness

- [ ] Docker and Docker Compose
- [ ] Automated testing with pytest
- [ ] GitHub Actions CI/CD
- [ ] Authentication and authorization
- [ ] Secure document handling
- [ ] Privacy and data deletion controls
- [ ] Deployment and documentation

### Phase 8 — Advanced Features

- [ ] Semantic skill matching
- [ ] Embedding-based retrieval
- [ ] Resume-to-job contextual analysis
- [ ] Job-seeker mode
- [ ] AI Resume Coach
- [ ] Contextual question answering over resumes

## Software Engineering Principles

The project aims to follow:

- Separation of Concerns (SoC)
- Single Responsibility Principle (SRP)
- Modular Architecture
- Strongly Typed Data Models
- Structured LLM Outputs
- Type Hints
- Environment-based Configuration
- Incremental Development
- Automated Testing
- Explainable and Evidence-based Evaluation

## License

This project is currently intended for educational and learning purposes.
