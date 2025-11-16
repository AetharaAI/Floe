# AetherComms

Agent registry and discovery service - "ICANN for AI Agents"

## Purpose
Centralized service for agent registration, discovery, and metadata management across the AetherPro ecosystem.

## Features
- Agent registration with capabilities
- Service discovery
- Health monitoring
- Version management
- Capability-based routing

## How It Works
1. Agents register themselves with capabilities and endpoints
2. Other agents query AetherComms to discover services
3. Dynamic routing based on agent capabilities
4. Health checks ensure agent availability

## Registry Schema
```
{
  "agent_id": "mini-flux-v1",
  "capabilities": ["image-generation", "style-transfer"],
  "endpoints": ["http://agent.local:8080"],
  "status": "active",
  "version": "1.0.0"
}
```

## Status
Design phase - architecting distributed agent registry
