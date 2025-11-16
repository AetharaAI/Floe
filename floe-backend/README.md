# Floe Backend

FastAPI backend for the Floe creative brainstorming agent.

## Features

- **Kimi K2 API Integration** - Primary via Moonshot, fallback to OpenRouter
- **RAG Context System** - Keyword-based document retrieval (upgradeable to vector search)
- **Session Management** - Persistent JSON storage with conversation history
- **Multi-turn Refinement** - Maintains context across brainstorming sessions

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your MOONSHOT_API_KEY

# Start server
python run.py
```

## Environment Variables

```bash
MOONSHOT_API_KEY=your_key_here      # Required
OPENROUTER_API_KEY=fallback_key     # Optional
MIRO_ACCESS_TOKEN=                  # Optional (future)
SERPER_API_KEY=                     # Optional (future)
DEBUG=True
```

## API Endpoints

- `GET /` - API info
- `GET /health` - Health check
- `POST /api/brainstorm` - Generate ideas
- `GET /api/sessions` - List sessions
- `GET /api/sessions/{id}` - Get session details

## Project Structure

```
app/
├── api/
│   └── brainstorm.py      # API routes
├── services/
│   ├── kimi_client.py     # Kimi K2 API wrapper
│   ├── rag_context.py     # Document retrieval
│   └── session_manager.py # Session persistence
├── config.py              # Settings
└── main.py               # FastAPI app

data/
├── aetherpro_docs/       # RAG knowledge base
└── sessions/             # Session JSON files
```

## Development

Run in development mode with auto-reload:

```bash
python run.py
```

Or use uvicorn directly:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Testing

```bash
# Health check
curl http://localhost:8000/health

# Brainstorm
curl -X POST http://localhost:8000/api/brainstorm \
  -H "Content-Type: application/json" \
  -d '{"prompt": "New features for AetherOS", "num_ideas": 5}'

# List sessions
curl http://localhost:8000/api/sessions
```
