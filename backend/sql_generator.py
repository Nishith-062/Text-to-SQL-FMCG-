import re

def validate_sql(sql_query: str) -> bool:
    """
    Safety layer to ensure only SELECT operations are allowed.
    Rejects any DROP, DELETE, UPDATE, INSERT, ALTER, TRUNCATE, etc.
    """
    # Remove all comments to prevent hiding malicious commands
    sql_clean = re.sub(r'--.*$', '', sql_query, flags=re.MULTILINE)
    sql_clean = re.sub(r'/\*.*?\*/', '', sql_clean, flags=re.DOTALL)
    
    # Check for forbidden keywords (case-insensitive)
    forbidden_keywords = [
        'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'TRUNCATE',
        'CREATE', 'GRANT', 'REVOKE', 'REPLACE', 'EXEC', 'EXECUTE'
    ]
    
    words = [word.upper() for word in re.findall(r'\b\w+\b', sql_clean)]
    
    for fw in forbidden_keywords:
        if fw in words:
            return False
            
    # Ensure it starts with SELECT or WITH
    first_word = words[0] if words else ''
    if first_word not in ['SELECT', 'WITH']:
        return False
        
    return True

def clean_sql_output(llm_output: str) -> str:
    """
    Extracts the SQL query from the LLM output, handling markdown blocks.
    """
    # Find sql blocks
    sql_match = re.search(r'```sql\s*(.*?)\s*```', llm_output, re.DOTALL | re.IGNORECASE)
    if sql_match:
        return sql_match.group(1).strip()
    
    # If no sql block, find any code block
    code_match = re.search(r'```(.*?)```', llm_output, re.DOTALL)
    if code_match:
        return code_match.group(1).strip()
        
    return llm_output.strip()
