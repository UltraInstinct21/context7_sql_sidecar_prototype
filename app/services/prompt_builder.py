def build_prompt(query: str, docs: str, schema: dict | None = None) -> str:
    schema_section = ""
    if schema:
        schema_section = f"\nDatabase schema:\n{schema}\n"
    return f"""You are a PostgreSQL expert. Use ONLY valid PostgreSQL syntax.
Documentation (use this as the authoritative reference):
{docs}
{schema_section}
User request: {query}
Return ONLY the SQL statement. No explanation, no markdown, no backticks."""