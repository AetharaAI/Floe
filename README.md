# Floe - Creative Brainstorm Agent

**Floe** is an AI-powered creative brainstorming agent for the AetherPro ecosystem, designed to generate, refine, and validate product ideas through multi-step reasoning.

![Built by AetherPro Technologies](https://img.shields.io/badge/Built%20by-AetherPro%20Technologies-blue)
![Powered by Kimi K2-Thinking](https://img.shields.io/badge/Powered%20by-Kimi%20K2--Thinking-green)

## Overview

Floe uses Kimi K2-Thinking's native reasoning chains to:

1. **Decompose** complex prompts into structured thinking
2. **Generate** 5-10 distinct, actionable ideas per session
3. **Validate** ideas against AetherPro ecosystem constraints
4. **Refine** through multi-turn conversations
5. **Export** to markdown, JSON, or visual mind maps

### Why "Floe"?

- **Homophone for "flow"** - captures the flow state of creativity
- **Actual word** (ice floe) - suggests ideas floating and connecting
- **Fits the Flux family** (Mini-Flux, Aletheia Flux) without being identical
- Clean, memorable, one-syllable name

## Key Features

- **Step-by-step reasoning chains** - Transparent AI thinking process
- **Context-aware** - RAG-powered with AetherPro ecosystem knowledge
- **Multi-turn refinement** - "Expand idea #3", "Combine ideas 2 and 5"
- **Cost-effective** - ~$0.05 per brainstorm session
- **Session persistence** - Save and resume brainstorming sessions
- **Beautiful UI** - Modern React + Tailwind interface

## Architecture

### Backend (Python FastAPI)
- **Kimi K2 API Integration** - Via Moonshot API with OpenRouter fallback
- **RAG Context System** - Loads AetherPro documentation for context
- **Session Management** - Persistent storage with conversation history
- **RESTful API** - Clean endpoints for brainstorming and sessions

### Frontend (React + TypeScript)
- **Modern React 18** - With TypeScript for type safety
- **Tailwind CSS** - Beautiful, responsive design
- **Real-time Updates** - Async API calls with loading states
- **Session History** - Browse and reload past brainstorms

## Project Structure

```
Floe/
├── floe-backend/
│   ├── app/
│   │   ├── api/           # API routes
│   │   ├── services/      # Core business logic
│   │   ├── models/        # Pydantic schemas
│   │   └── main.py        # FastAPI app
│   ├── data/
│   │   ├── aetherpro_docs/   # RAG knowledge base
│   │   └── sessions/         # Session storage
│   ├── requirements.txt
│   └── run.py
│
└── floe-frontend/
    ├── src/
    │   ├── components/    # React components
    │   ├── api/          # API client
    │   └── App.tsx       # Main app
    ├── package.json
    └── vite.config.ts
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- Moonshot API key (get from https://platform.moonshot.cn/)

### Backend Setup

```bash
cd floe-backend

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

Backend will run at http://localhost:8000

### Frontend Setup

```bash
cd floe-frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run at http://localhost:5173

## Usage

1. **Enter a prompt** - e.g., "New features for AetherOS that improve developer experience"
2. **Select number of ideas** - Choose 3, 5, 7, or 10 ideas
3. **Generate** - Floe will brainstorm with step-by-step reasoning
4. **Refine** - Use quick refinements or custom prompts to dive deeper
5. **Save** - Sessions are automatically saved for later review

### Example Prompts

- "New monetization strategies for AetherStudio"
- "Features to make AetherOS more developer-friendly"
- "Ways to integrate AetherGrid with existing agent frameworks"
- "Creative use cases for Mini-Flux in the marketplace"
- "Improvements for Aletheia Flux research capabilities"

## API Endpoints

### `POST /api/brainstorm`

Generate ideas or refine existing session.

**Request:**
```json
{
  "prompt": "Your brainstorm prompt",
  "num_ideas": 5,
  "session_id": "optional-for-refinement"
}
```

**Response:**
```json
{
  "session_id": "uuid",
  "ideas": ["Idea 1...", "Idea 2..."],
  "reasoning": "Step-by-step thinking...",
  "cost_estimate": 0.048,
  "tokens_used": 4000,
  "model": "moonshot-v1-128k"
}
```

### `GET /api/sessions`

List recent brainstorm sessions.

### `GET /api/sessions/{session_id}`

Get full session details including conversation history.

## Cost Estimation

- **Kimi K2-Thinking pricing:** ~$0.012 per 1K tokens
- **Average brainstorm:** ~4,000 tokens = $0.048
- **Development budget:** <$50 total
- **Production usage:** ~$2-5 per day (40-100 sessions)

## Success Metrics

- ✅ Generate 5-10 actionable ideas in <30 seconds
- ✅ 80%+ ideas reference AetherPro ecosystem correctly
- ✅ Cost per session: <$0.10 average
- ✅ Multi-turn refinement works smoothly

## Tech Stack

**Backend:**
- FastAPI - Async web framework
- OpenAI Python client - Compatible with Moonshot API
- Pydantic - Data validation
- python-dotenv - Environment variables

**Frontend:**
- React 18 - UI framework
- TypeScript - Type safety
- Tailwind CSS - Styling
- Vite - Build tool

## Development Timeline

Built following **The Cory Method** - complete build specification with all 7 phases:

1. ✅ Design & Vision
2. ✅ Requirements & Constraints
3. ✅ Component Inventory
4. ✅ Build Instructions
5. ✅ Testing & Validation
6. ✅ Deployment
7. ✅ Post-MVP Roadmap

## Future Enhancements

### Phase 2: Tool Integration
- Miro board generation
- Web search validation (Tavily/Serper)
- Export to various formats

### Phase 3: Advanced RAG
- Vector embeddings (ChromaDB)
- Semantic search
- GitHub repo integration

### Phase 4: AetherPro Integration
- AetherBus messaging
- AetherComms registry
- Inter-agent brainstorming

## License

Built by **AetherPro Technologies LLC**

## Support

For issues and feature requests, please open an issue in this repository.

---

**Built with The Cory Method™**
**Founder: Cory Gibson**
*"From electrician to AI architect - building Linux for AI, one agent at a time."*
