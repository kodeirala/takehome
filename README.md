# AI Intern Take-Home

Part 1 cleans noisy helpdesk tickets and does basic NLP.  
Part 2 fetches posts from a public API and handles request failures.  
Part 3 written answers are in `ANSWERS.md`.

## Project structure

```text
task1_nlp_cleaner.py
task2_api_client.py
ANSWERS.md
requirements.txt
data/support_tickets.json    # sample input
data/cleaned_tickets.json    # created by task 1
```

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

macOS / Linux:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```powershell
python task1_nlp_cleaner.py
python task2_api_client.py
```

**Part 1** removes duplicate and empty tickets, strips HTML, tokenizes queries, prints category counts and the top 5 keywords, then writes `data/cleaned_tickets.json`.

**Part 2** GETs `https://jsonplaceholder.typicode.com/posts`, keeps the first 5 posts, and maps them to `doc_id`, `title`, `content`, and `word_count`. If the request times out, cannot connect, or returns an HTTP error, it logs a warning and returns 2 mock documents.

To test the fallback, change `API_URL` to a broken URL or run the script offline.

## Assumptions

- Duplicates are detected by `ticket_id`; the first copy is kept.
- Tickets with `query` set to `null`, `""`, or only spaces are dropped.
- HTML is removed with a regex for tags like `<br>`.
- Tokens are made by lowercasing, replacing non-alphanumeric characters with spaces, then splitting. Stop words are the list from the assignment.

## Challenges

- Cleaning tickets enough to be useful without changing their meaning.
- Handling API failures so the script still returns documents instead of crashing.
