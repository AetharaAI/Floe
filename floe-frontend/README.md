# Floe Frontend

Modern React + TypeScript frontend for the Floe creative brainstorming agent.

## Features

- **Beautiful UI** - Tailwind CSS with gradient backgrounds
- **Real-time Updates** - Async API calls with loading states
- **Session History** - Browse and reload past brainstorms
- **Multi-turn Refinement** - Quick refinements and custom prompts
- **Reasoning Chains** - Toggle visibility of AI thinking process

## Setup

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run at http://localhost:5173

## Environment Variables

Create a `.env` file:

```bash
VITE_API_URL=http://localhost:8000
```

## Build for Production

```bash
# TypeScript compile + Vite build
npm run build

# Preview production build
npm run preview
```

## Project Structure

```
src/
├── components/
│   ├── BrainstormInput.tsx    # Prompt entry
│   ├── IdeaList.tsx           # Display ideas
│   ├── ThinkingChain.tsx      # Reasoning display
│   ├── SessionHistory.tsx     # Past sessions
│   └── LoadingSpinner.tsx     # Loading state
├── api/
│   └── client.ts             # API wrapper
├── App.tsx                   # Main app
├── index.tsx                 # Entry point
└── index.css                 # Tailwind imports
```

## Components

### BrainstormInput

Prompt entry with:
- Textarea for prompt (min 10 chars)
- Dropdown for number of ideas (3, 5, 7, 10)
- Example prompts for quick start

### IdeaList

Displays generated ideas with:
- Formatted idea cards
- Cost and token estimates
- Quick refinement buttons
- Custom refinement input

### ThinkingChain

Shows step-by-step reasoning from Kimi K2 model.

### SessionHistory

Sidebar with recent sessions - click to reload.

## Development

This project uses:
- **Vite** - Fast build tool
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first styling
- **React 18** - Modern React with hooks

## Deployment

Deploy to Vercel, Netlify, or any static hosting:

```bash
npm run build
# Upload dist/ folder
```
