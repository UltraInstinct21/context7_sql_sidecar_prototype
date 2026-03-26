![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-ready-green)

# Context7 SQL Sidecar Prototype

A FastAPI prototype application that uses **Context7** to generate and validate grounded PostgreSQL queries leveraging Large Language Models (LLMs). The app fetches relevant documentation based on a user's query and PostgreSQL version, injects it into prompt context, and returns accurately structured queries, minimizing hallucinations.

## Features

- **Document Grounding**: Fetches relevant PostgreSQL documentation based on user queries dynamically.
- **SQL Generation**: Constructs precise SQL statements grounded in official documentation using AI.
- **Query Validation**: Automatically validates AI-generated queries to ensure syntax accuracy.
- **Comparison Engine**: Easily assess output quality by comparing standard LLM-generated queries with Context7-grounded queries side-by-side.

## Endpoints

- **`POST /generate`**: 
  - **Description**: Generates grounded SQL based on the provided query.
  - **Inputs**: `query` (string), `pg_version` (string, e.g., "15").
  - **Process**: Fetches documentation via Context7, builds a prompt, generates SQL with an LLM, validates it, and returns the grounded SQL along with used documentation.

- **`POST /compare`**: 
  - **Description**: Runs an A/B test between raw LLM generation and Context7 documentation-grounded generation.
  - **Inputs**: `query` (string), `pg_version` (string, e.g., "15").
  - **Process**: Generates SQL twice—once plainly and once using contextually grounded documentation. Returns both results alongside the used docs for comparison.

## Setup Instructions

### Prerequisites
- Python 3.9+
- A `.env` file configured with your relevant API keys (e.g., OpenAI).

### Installation

1. **Clone the repository** (if not already done) and navigate into the project directory:
   ```bash
   cd context7-proto
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Ensure you have a `.env` file in the root folder with necessary variables for the application (e.g., your LLM provider tokens).

### Running the Application

Start the local server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The application will be accessible at `http://127.0.0.1:8000`. 
Check `http://127.0.0.1:8000/docs` to interact with the interactive Swagger UI and test the endpoints directly from your browser.
