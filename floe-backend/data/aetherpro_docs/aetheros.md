# AetherOS

AetherOS is the foundational async runtime for AI agent coordination - "Linux for AI."

## Core Principles
- Framework-agnostic (works with LangChain, CrewAI, AutoGen, custom agents)
- Event-driven architecture (async/await based)
- No vendor lock-in (self-hosted, open infrastructure)

## Key Components
- **AetherBus:** Async messaging layer (like Kafka for agents)
- **AetherComms:** Agent registry and discovery (like ICANN for agents)
- **Event Loop:** Always-on coordination runtime

## Status
Architecture phase - building core async kernel separate from LLM layer.

## Integration Points
Agents can communicate via:
- HTTP REST APIs
- Redis pub/sub
- WebSocket connections
