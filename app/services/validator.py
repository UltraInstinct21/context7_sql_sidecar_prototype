DANGEROUS = {"DROP", "TRUNCATE", "DELETE", "ALTER", "GRANT", "REVOKE"}
def validate_sql(sql: str) -> tuple[bool, str]:
    upper = sql.upper()
    for kw in DANGEROUS:
        if kw in upper:
            return False, f"Refused: {kw} detected"
    if not any(k in upper for k in ["SELECT", "WITH", "INSERT"]):
        return False, "No recognised DML keyword found"
    if ";" not in sql:
        return False, "Missing semicolon"
    return True, "OK"