const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const brainstormAPI = {
  async create(prompt: string, numIdeas: number = 5) {
    const response = await fetch(`${API_BASE_URL}/api/brainstorm`, {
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

  async refine(sessionId: string, prompt: string) {
    const response = await fetch(`${API_BASE_URL}/api/brainstorm`, {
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
    const response = await fetch(`${API_BASE_URL}/api/sessions`);

    if (!response.ok) {
      throw new Error('Failed to load sessions');
    }

    return response.json();
  },

  async getSession(sessionId: string) {
    const response = await fetch(`${API_BASE_URL}/api/sessions/${sessionId}`);

    if (!response.ok) {
      throw new Error('Failed to load session');
    }

    return response.json();
  },
};
