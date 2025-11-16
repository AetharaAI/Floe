import { useEffect, useState } from 'react';
import { brainstormAPI } from '../api/client';

interface Session {
  session_id: string;
  timestamp: string;
  prompt: string;
  num_ideas: number;
}

interface Props {
  onLoadSession: (session: any) => void;
}

export function SessionHistory({ onLoadSession }: Props) {
  const [sessions, setSessions] = useState<Session[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadSessions();
  }, []);

  const loadSessions = async () => {
    try {
      const data = await brainstormAPI.listSessions();
      setSessions(data);
    } catch (error) {
      console.error('Failed to load sessions:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSessionClick = async (sessionId: string) => {
    try {
      const session = await brainstormAPI.getSession(sessionId);
      onLoadSession(session);
    } catch (error) {
      console.error('Failed to load session:', error);
    }
  };

  if (loading || sessions.length === 0) {
    return null;
  }

  return (
    <div className="fixed right-4 top-4 w-80 bg-white rounded-lg shadow-lg p-4 max-h-96 overflow-y-auto">
      <h3 className="text-lg font-semibold mb-3">Recent Sessions</h3>
      <div className="space-y-2">
        {sessions.map((session) => (
          <button
            key={session.session_id}
            onClick={() => handleSessionClick(session.session_id)}
            className="w-full text-left p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition"
          >
            <p className="text-sm font-medium text-gray-900 truncate">
              {session.prompt}
            </p>
            <p className="text-xs text-gray-500 mt-1">
              {new Date(session.timestamp).toLocaleDateString()} • {session.num_ideas} ideas
            </p>
          </button>
        ))}
      </div>
    </div>
  );
}
