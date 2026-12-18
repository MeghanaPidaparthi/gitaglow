# GitaGlow

A Bhagavad Gita study app (Chapters 1 and 2) where explanations cite exact verse IDs and translations, and the app refuses to answer when retrieved sources do not support a claim.

> **Study-aid disclaimer:** GitaGlow is a study aid for reading and searching verses, not a religious authority, source of personal advice, or predictor.

## What Makes It Different

- **Grounded retrieval:** Answers are generated only from retrieved Chapters 1 and 2 verses.
- **Threshold gating (FR6):** If the top retrieval similarity score is below threshold `R`, the backend refuses without calling the answering model.
- **Code-enforced citations (FR5):** Every cited `[chapter:verse]` ID must exist in the retrieved set; ungrounded responses are discarded and replaced with a refusal.
- **Clear UI separation (FR7):** AI-generated text is visibly labelled **AI-assisted explanation** and kept separate from verse text, transliteration, word meanings, and attributed translations.

## Architecture

```text
React + TS (Vite) --HTTPS--> FastAPI --> Chroma (persisted verse embeddings)
                                 |
                                 +--> Gemini (embeddings + structured Q&A)

```

* **Data:** `data/verses.json` (Chapters 1 and 2 with source and licence metadata), `data/eval_questions.json` (20 questions: 15 answerable, 5 out-of-scope/refusal).
* **Backend:** `backend/app/ingest.py` (offline Chroma indexing), `backend/app/main.py` (REST API), `backend/app/rag.py` (retrieval, gating, retries, citation post-check).
* **Frontend:** `frontend/` (Home, Chapter, Verse, Ask, and About views with Devanagari rendering via `Noto Sans Devanagari`).

## API Endpoints

| Method & Path | Purpose |
| --- | --- |
| `GET /chapters` | Chapters 1 and 2 with verse counts |
| `GET /chapters/{n}/verses` | Verses in chapter `n` |
| `GET /verses/{ch}/{v}` | Single verse with Sanskrit, transliteration, word meanings, and attributed translations |
| `GET /search?q=` | Top 5 semantic matches with similarity scores |
| `POST /ask` | Accepts `{"question": "..."}`; returns `answer`, `citations`, and `refused` |

## Local Setup

### 1. Validate Data (G1)

```powershell
python data/validate_verses.py

```

### 2. Backend & Chroma Index (G2–G3)

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Add your GEMINI_API_KEY to backend/.env (git-ignored)

python -m app.ingest
uvicorn app.main:app --reload --port 8000

```

### 3. Frontend (G4)

```powershell
cd frontend
npm install
npm run dev

```

## Evaluation (20 Questions: 15 Answerable, 5 Refusal)

Update this table after running G5 (`results/eval_before.json`) and G6 (`results/eval_after.json`):

| Metric | Before Fixes (G5) | After Fixes & Tuning R (G6) | Notes |
| --- | --- | --- | --- |
| Retrieval hit@5 | *TBD* | *TBD* | Expected verse in top 5 |
| Citation correctness | *TBD* | *TBD* | Manual check of cited verses |
| Refusal accuracy | *TBD* | *TBD* | Off-topic refused, in-scope answered |
| Post-check rejections | *TBD* | *TBD* | Responses discarded by FR5 |

## Sources, Licences & Limitations

* Every non-Sanskrit text field requires a recorded `source` and `license` in `data/verses.json`; unverified sources are excluded.
* **Scope limits:** Chapters 1 and 2 only, English translations only, no audio/accounts/bookmarks, and no outside-text answers.
* **Demo link:** *Add deployed URL in G7.*
* **Screenshots:** *Add UI and refusal screenshots in G7.*

```

To save it without BOM in PowerShell 5.1:

```powershell
$utf8NoBom = New-Object System.Text.UTF8Encoding $false
# Paste the markdown above into a here-string if writing from the shell, or save directly in your editor as UTF-8.

```