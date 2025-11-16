const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const brainstormAPI = {
  // V1 API (original)
  async create(prompt: string, numIdeas: number = 5) {
    const response = await fetch(`${API_BASE_URL}/api/v1/brainstorm`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt,
        num_ideas: numIdeas,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to generate ideas');
    }

    return response.json();
  },

  // V2 API (enhanced with all new features)
  async createEnhanced(options: {
    prompt: string;
    numIdeas?: number;
    sessionId?: string;
    creativityMode?: string;
    includeInspiration?: boolean;
    enableWebResearch?: boolean;
    enableAletheia?: boolean;
    isVoiceInput?: boolean;
    voiceTranscript?: string;
  }) {
    const response = await fetch(`${API_BASE_URL}/api/v2/brainstorm`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt: options.prompt,
        num_ideas: options.numIdeas || 5,
        session_id: options.sessionId,
        creativity_mode: options.creativityMode || 'balanced',
        include_inspiration: options.includeInspiration !== false,
        enable_web_research: options.enableWebResearch !== false,
        enable_aletheia: options.enableAletheia || false,
        is_voice_input: options.isVoiceInput || false,
        voice_transcript: options.voiceTranscript,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to generate ideas');
    }

    return response.json();
  },

  async refine(sessionId: string, prompt: string) {
    const response = await fetch(`${API_BASE_URL}/api/v1/brainstorm`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt,
        session_id: sessionId,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to refine ideas');
    }

    return response.json();
  },

  async listSessions() {
    const response = await fetch(`${API_BASE_URL}/api/v1/sessions`);

    if (!response.ok) {
      throw new Error('Failed to load sessions');
    }

    return response.json();
  },

  async getSession(sessionId: string) {
    const response = await fetch(`${API_BASE_URL}/api/v1/sessions/${sessionId}`);

    if (!response.ok) {
      throw new Error('Failed to load session');
    }

    return response.json();
  },

  async getCreativityModes() {
    const response = await fetch(`${API_BASE_URL}/api/v2/creativity-modes`);

    if (!response.ok) {
      throw new Error('Failed to load creativity modes');
    }

    return response.json();
  },

  async getInspiration() {
    const response = await fetch(`${API_BASE_URL}/api/v2/inspiration`);

    if (!response.ok) {
      throw new Error('Failed to get inspiration');
    }

    return response.json();
  },

  async getWarmUp() {
    const response = await fetch(`${API_BASE_URL}/api/v2/warm-up`);

    if (!response.ok) {
      throw new Error('Failed to get warm-up exercise');
    }

    return response.json();
  },

  async getEvolutionGraph(sessionId?: string) {
    const url = sessionId
      ? `${API_BASE_URL}/api/v2/evolution/graph?session_id=${sessionId}`
      : `${API_BASE_URL}/api/v2/evolution/graph`;

    const response = await fetch(url);

    if (!response.ok) {
      throw new Error('Failed to load evolution graph');
    }

    return response.json();
  },

  async rateIdea(ideaId: string, rating: number, notes?: string) {
    const response = await fetch(`${API_BASE_URL}/api/v2/idea/rate`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        idea_id: ideaId,
        rating,
        notes,
      }),
    });

    if (!response.ok) {
      throw new Error('Failed to rate idea');
    }

    return response.json();
  },

  async createMindMap(sessionId: string, boardName?: string) {
    const response = await fetch(`${API_BASE_URL}/api/v2/mindmap/create`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        session_id: sessionId,
        board_name: boardName,
      }),
    });

    if (!response.ok) {
      throw new Error('Failed to create mind map');
    }

    return response.json();
  },
};
