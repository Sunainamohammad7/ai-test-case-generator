# AI-Powered Test Case Generator

## Project Overview

An AI-powered backend application that generates structured
software test cases from natural-language requirements using
Google Gemini.

The application combines Generative AI, structured output
validation, constraint-aware semantic caching, and requirement
change-impact analysis to improve software testing efficiency
and reliability.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- Gemini Embeddings
- Pydantic
- SQLite
- Cosine Similarity
- PyTest
- Uvicorn

## Key Features

- Generates positive, negative, and boundary test cases.
- Returns structured JSON with requirement references.
- Validates AI-generated output using Pydantic.
- Detects duplicate IDs and invalid test case fields.
- Supports exact-match and semantic caching.
- Prevents unsafe cache reuse when business constraints change.
- Provides explainable cache reuse and bypass decisions.
- Analyzes requirement changes and classifies impacted tests.
- Includes prompt-injection safeguards and API error handling.
- Provides automated tests and interactive Swagger documentation.

## Application Workflow

```mermaid
flowchart TD
    A[User Requirement] --> B[FastAPI Validation]
    B --> C{Exact Cache Match?}
    C -->|Yes| D[Reuse Cached Response]
    C -->|No| E[Semantic Similarity Search]
    E --> F{Safe Cache Match?}
    F -->|Yes| D
    F -->|No| G[Gemini AI Generation]
    G --> H[Pydantic Validation]
    H -->|Valid| I[Store in SQLite]
    H -->|Invalid| J[Reject Response]
    I --> K[JSON Response]
    D --> K
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/generate-test-cases` | Generate or retrieve test cases |
| POST | `/analyze-change-impact` | Analyze requirement changes |
| GET | `/docs` | Interactive API documentation |

## How to Run

1. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment (Windows PowerShell):

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables in `.env`:

   ```env
   GEMINI_API_KEY=your_api_key_here
   SIMILARITY_THRESHOLD=0.85
   ```

5. Start the application:

   ```bash
   python -m uvicorn app.main:app --reload
   ```

6. Open Swagger UI:

   http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest tests/ -v
```

Automated tests cover output validation, cache reuse,
constraint mismatches, requirement change-impact analysis,
and prompt-injection handling.

## Known Limitations

- AI-generated test cases require human review.
- Constraint extraction supports recognized business rules.
- Live generation depends on Gemini API availability.

## Future Enhancements

- AI agent and tool-calling integration.
- Requirement coverage and quality scoring.
- Human-in-the-loop review and approval.
- Jira and Azure DevOps integration.
- RAG-based test case retrieval.
