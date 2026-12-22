# ResolveAI
An AI triage desk for college complaints, built with Django, LangGraph and sentence embeddings.

## How it works
```mermaid
flowchart LR
  A[Complaint] --> B[Duplicate check] --> C[Policy retrieval] --> D[LLM triage and draft] --> E[Staff approval] --> F[Student sees reply]
```
- The LLM returns a structured category, priority, reason and reply
- Retrieval grounds the draft in your own policies
- Cosine similarity flags likely duplicate complaints
- A deadline is set by priority: Urgent 4h, High 24h, Medium 72h, Low 120h
- If the LLM is unavailable, the complaint is saved for manual triage

## Run
Needs Python 3.10+ and an LLM. For local use, install [Ollama](https://ollama.com) and run `ollama pull llama3.1`.
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env           # Windows: copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed
python manage.py runserver
```
The embedding model downloads on first use. Students use `/`, staff use `/queue/`, policies are edited in `/admin/`. Tests: `python manage.py test`.

## Docker
Set a real `DJANGO_SECRET_KEY` in `.env`. To reach Ollama on your machine, set `LLM_BASE_URL=http://host.docker.internal:11434/v1` (Ollama may need `OLLAMA_HOST=0.0.0.0`).
```bash
docker compose up --build
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py seed
```

## Limitations
Demo project: sample policies are made up, there is no rate limit or student login, triage runs inside the web request, and similarity thresholds (0.8 and 0.25) are untuned. Staff should check every draft.
