# Architecture

## High-Level Architecture Diagram
```mermaid
graph TD
    User([Business User]) --> UI[Next.js Chat Interface]
    UI -- "Natural Language Query" --> API[FastAPI Backend]
    
    subgraph Backend Services
        API --> Validator[Security Validator]
        Validator -- "Valid / SELECT only" --> LLM1[Gemini: Text-to-SQL]
        LLM1 --> DB[(SQLite / Supabase)]
        DB -- "Raw Data Rows" --> LLM2[Gemini: Insights Generation]
    end
    
    LLM2 -- "Summarized Insight + SQL" --> API
    API --> UI
```

## Component Breakdown

1. **Frontend (Next.js)**
   - Provides a conversational AI feel.
   - Responsible for presenting both the generated AI summary and the tabular data results (when applicable).
   - Designed with a premium dark-mode aesthetic.

2. **Backend (FastAPI)**
   - Acts as the orchestrator.
   - Exposes a REST API (`/api/query`) to bridge the frontend, database, and LLMs.
   - Built for high performance and asynchronous execution.

3. **Database Layer (SQLAlchemy + SQLite/Supabase)**
   - Abstracted via SQLAlchemy models to allow easy swapping between local SQLite prototyping and production Supabase.
   - Normalized structure for FMCG data (`products`, `stores`, `sales_promotions`, `inventory`).

4. **AI Generation (Gemini)**
   - Utilizes `gemini-1.5-pro` for complex schema understanding and SQL syntax generation.
   - Uses a two-pass approach:
     - **Pass 1:** Generate purely syntactic SQL based on schema.
     - **Pass 2:** Read the resulting data and summarize it in business language, shielding the user from technical table structures.

5. **Safety Layer**
   - Implemented in `sql_generator.py`.
   - Intercepts all generated SQL before execution.
   - Uses regex and keyword parsing to drop malicious queries (e.g., `DROP TABLE`, `UPDATE`).
   - Essential for preventing prompt-injection attacks.
