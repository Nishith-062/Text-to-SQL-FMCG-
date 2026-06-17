# FMCG Text-to-SQL Analytics Presentation

## Slide 1: Problem Statement
**The Data Bottleneck**
Business teams (marketing, sales) lack immediate access to FMCG insights. They rely on slow data-engineering queues to write SQL for basic questions like "Which promotion performed best last week?".

## Slide 2: Current Pain
**Delayed Decisions & Stale Data**
- Reporting dashboards are rigid and predefined.
- Ad-hoc requests take days.
- Stockout causes go unnoticed until end-of-month reporting.

## Slide 3: Architecture
**AI-Powered Orchestration**
- **Frontend:** Next.js Chat Interface
- **Backend:** FastAPI for robust API routing
- **AI Engine:** Gemini for Text-to-SQL translation
- **Data:** SQLite/Supabase handling sales, promotions, and inventory.

## Slide 4: Data Model
**Synthetic yet Realistic FMCG Data**
- 20 Products, 40 Stores.
- 24 Weeks of daily granularity (19.2K records).
- Realistic promotional uplift algorithms (BOGO, Bundle, Price Cut).
- Inventory calculations modeling opening/closing stock and stockouts.

## Slide 5: Agent Flow
**From Intent to Insight**
1. User types question.
2. Gemini translates to SQL based on schema.
3. Backend validates SQL (Safety Layer).
4. SQL executes against Database.
5. Gemini translates tabular data into a business summary.

## Slide 6: Demo
**Live Interaction**
*(Placeholder for live demonstration or screenshots showcasing the dark-mode UI, tabular data rendering, and conversational flow)*

## Slide 7: Results
**Performance and Precision**
- Instant turnaround on complex ad-hoc queries.
- Clean presentation of tabular data alongside AI-driven insights.

## Slide 8: Evaluation
**Testing the Edges**
Successfully handles:
- Cross-table joins (e.g., matching sales to product categories).
- Aggregations and grouping (Top ROI, Worst performing).
- Null states and edge cases (No promotions active).

## Slide 9: Risks
**Safety & Hallucinations**
- **Risk:** Malicious query generation.
  - **Mitigation:** Strict Python validation layer allowing only `SELECT`.
- **Risk:** AI Hallucination.
  - **Mitigation:** System strictly relies on query results, not internal AI knowledge, to form insights.

## Slide 10: Future Work (Version 2)
**Evolving the Agent**
- **Forecasting:** Integrating predictive models for stockouts.
- **Anomaly Detection:** Nightly cron jobs that alert managers of sudden sales drops.
- **Auto-generated Reports:** Weekly email digests summarizing key metrics.
