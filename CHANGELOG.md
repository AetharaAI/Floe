# Changelog

All notable changes to Floe will be documented in this file.

## [2.0.0] - 2025-11-16

### 🚀 Major Enhancements - Flow-State Creative Powerhouse

This release transforms Floe from a simple brainstorming tool into a **truly versatile flow-state creative agent** with advanced thinking modes, voice integration, web research, and agent collaboration.

### Added

#### 🎨 **9 Creativity Modes**
- **Balanced**: Default creative yet practical mode
- **Divergent**: Maximum creativity - quantity over quality
- **SCAMPER**: Structured creative manipulation (Substitute, Combine, Adapt, Modify, Put to use, Eliminate, Reverse)
- **First Principles**: Break down to fundamental truths
- **Lateral Thinking**: Cross-domain analogies and unexpected connections
- **Constraint Boxing**: Creative limits boost innovation
- **Reverse Thinking**: Do the opposite to find new solutions
- **Rapid Fire**: Speed over depth - fast idea generation
- **Deep Dive**: Progressive elaboration from seed idea

#### 🎤 **MiniMax Voice Integration**
- Stream of consciousness voice input
- Real-time audio transcription
- Audio level visualization
- Natural thought processing
- Perfect for "hit the mic button and just talk it out"

#### 🌐 **Web Research Integration (Tavily API)**
- Real-time web context enrichment
- Idea validation and market research
- Find existing solutions and gaps
- Cross-domain analogies from web search
- Risk assessment based on market saturation

#### 🤝 **AetherPro Agent Collaboration**
- **Aletheia Flux**: Research and fact-checking integration
- **Mini-Flux**: Visual mockup generation for ideas
- **Persi**: Task breakdown and planning
- Agent orchestration for collaborative brainstorming

#### 📊 **Idea Evolution Tracking**
- Complete idea genealogy system
- Track parent-child idea relationships
- Rate and track implementation status
- Evolution graph visualization
- Statistics on idea generation patterns
- Top-rated and implemented ideas tracking

#### 🗺️ **Miro Mind Map Generation**
- Auto-generate visual mind maps from sessions
- Shareable Miro boards
- Ideas as sticky notes with connections
- Automatic radial layout

#### 🔄 **Progressive Elaboration Workflow**
- **Diverge**: Generate 10-50 rapid ideas
- **Cluster**: Auto-group by theme
- **Converge**: Refine top clusters into polished concepts
- Complete diverge-cluster-converge cycle

#### ✨ **Inspiration Engine**
- Random creative sparks
- Creative warm-up exercises
- Flow-state activation prompts
- Cross-domain inspiration triggers

### Changed

#### API Structure
- Added **v2 API** with all enhanced features (`/api/v2`)
- Maintained **v1 API** for backward compatibility (`/api/v1`)
- Enhanced request/response models with enrichment data

#### Backend Services
- `EnhancedKimiClient`: Extends base with creativity modes
- `WebResearch`: Tavily integration for real-time context
- `VoiceHandler`: MiniMax voice transcription
- `AgentOrchestrator`: Multi-agent collaboration
- `IdeaEvolution`: Genealogy and tracking system
- `CreativityModes`: 9 thinking frameworks
- `MiroIntegration`: Visual mind map generation

#### Frontend Components
- `CreativityModeSelector`: UI for mode selection
- `VoiceInput`: Stream of consciousness recording
- `App-Enhanced.tsx`: Full v2.0 feature integration
- Enhanced API client with v2 endpoint support

#### Configuration
- Added MiniMax API keys
- Added Tavily API key
- Added agent URLs for orchestration
- Feature flags for optional services

### Technical Improvements

#### Dependencies
- Added `httpx` for async HTTP requests
- Added `python-multipart` for file uploads

#### Documentation
- Comprehensive CHANGELOG
- Updated README with v2.0 features
- API endpoint documentation
- Setup instructions for new services

## [1.0.0] - 2025-11-16

### Initial Release

#### Core Features
- Kimi K2-Thinking integration
- RAG-powered AetherPro context
- Session management
- Multi-turn refinement
- FastAPI backend
- React + TypeScript frontend
- 9 AetherPro ecosystem documentation files

---

## Future Roadmap

### v2.1 (Planned)
- WebSocket streaming for real-time voice transcription
- Collaborative brainstorming (multi-user sessions)
- Chrome extension for quick capture
- Slack/Discord integration

### v2.2 (Planned)
- AetherBus message integration
- Custom creativity mode creation
- Idea templates and frameworks
- Export to Notion, Obsidian, Roam

### v3.0 (Planned)
- Vector-based RAG with ChromaDB
- Fine-tuned models on user's best ideas
- AI-powered idea clustering (ML-based)
- Mobile app (React Native)
