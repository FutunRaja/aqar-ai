# AQAR AI | عقار
Bilingual Saudi real estate decision-support assistant. SDAIA Academy AE-203 capstone MVP.

## Features
- Search 180 reproducible fictional listings across Riyadh, Jeddah and Dammam.
- Estimate fixed monthly financing payments.
- Ask in Arabic or English using Gemini tool calling and a curated official-source corpus.
- Without a key, property search, finance and extractive source retrieval work offline.
- FastAPI endpoints with Pydantic input schemas.

## Run locally
```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m streamlit run streamlit_app.py
```
Optional API: `python -m uvicorn api:app --port 8000` (interactive docs at /docs).
Set GEMINI_API_KEY in the process environment or Streamlit secrets. Optionally set GEMINI_MODEL in the environment. Never commit credentials.

## Deploy
At https://share.streamlit.io/ choose the existing GitHub repository FutunRaja/aqar-ai, branch main, entrypoint streamlit_app.py. Add GEMINI_API_KEY in Advanced settings / Secrets if using Gemini. The Streamlit app calls shared Python functions directly; the separate API requires its own Python hosting if needed.

## Architecture
```mermaid
flowchart TD
    UI[Streamlit UI] --> CORE[Deterministic tools]
    API[FastAPI] --> CORE
    UI --> ENG[Assistant engine]
    API --> ENG
    ENG --> GUARD[Input checks]
    GUARD --> LLM[Gemini or offline retrieval]
    LLM --> CORE
    CORE --> DATA[Synthetic listings]
    CORE --> KNOW[Official source notes]
```

## Sources
- [REGA advertisement verification](https://rega.gov.sa/en/rega-services/real-estate-enquiries/inquiry-about-real-estate-advertisement-license/)
- [REGA brokerage law](https://rega.gov.sa/en/laws-and-decisions/regulations-and-by-laws/rules/real-estate-brokerage-law/)
- [ZATCA transaction tax](https://www.zatca.gov.sa/en/RulesRegulations/Taxes/Pages/RETTRegulation.aspx)
- [GASTAT historical market report Q4 2025](https://www.stats.gov.sa/en/w/news/157)

## Evaluation and limitations
See [evaluation](docs/EVALUATION.md). The app is educational, not a broker or lender. Listings are generated and are not actual offers. Financing is illustrative and excludes fees, taxes and insurance. The small corpus is a lexical retrieval baseline, not embedding hybrid search. Input checks are limited and do not guarantee privacy or injection resistance. Gemini is optional and requires separate live evaluation. No claim of current market prices or loan eligibility. No deployment or live model results are claimed until verified.
