import { useState } from 'react';
import { BrainstormInput } from './components/BrainstormInput';
import { IdeaList } from './components/IdeaList';
import { ThinkingChain } from './components/ThinkingChain';
import { SessionHistory } from './components/SessionHistory';
import { LoadingSpinner } from './components/LoadingSpinner';
import { brainstormAPI } from './api/client';

interface BrainstormResult {
  session_id: string;
  ideas: string[];
  reasoning: string;
  cost_estimate: number;
  tokens_used: number;
  model: string;
}

function App() {
  const [result, setResult] = useState<BrainstormResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showReasoning, setShowReasoning] = useState(false);

  const handleBrainstorm = async (prompt: string, numIdeas: number = 5) => {
    setLoading(true);
    setError(null);

    try {
      const data = await brainstormAPI.create(prompt, numIdeas);
      setResult(data);
    } catch (err: any) {
      setError(err.message || 'Failed to generate ideas');
    } finally {
      setLoading(false);
    }
  };

  const handleRefine = async (refinementPrompt: string) => {
    if (!result) return;

    setLoading(true);
    setError(null);

    try {
      const data = await brainstormAPI.refine(
        result.session_id,
        refinementPrompt
      );
      setResult(data);
    } catch (err: any) {
      setError(err.message || 'Failed to refine ideas');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold text-gray-900 mb-2">
            Floe
          </h1>
          <p className="text-xl text-gray-600">
            Creative Brainstorm Agent • Powered by Kimi K2-Thinking
          </p>
          <p className="text-sm text-gray-500 mt-2">
            Built by AetherPro Technologies
          </p>
        </header>

        {/* Main Content */}
        <div className="max-w-6xl mx-auto">
          {!result && !loading && (
            <BrainstormInput onSubmit={handleBrainstorm} />
          )}

          {loading && (
            <LoadingSpinner message="Floe is thinking..." />
          )}

          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
              <p className="text-red-800">{error}</p>
            </div>
          )}

          {result && !loading && (
            <>
              <IdeaList
                ideas={result.ideas}
                onRefine={handleRefine}
                costEstimate={result.cost_estimate}
                tokensUsed={result.tokens_used}
              />

              <button
                onClick={() => setShowReasoning(!showReasoning)}
                className="mt-4 text-blue-600 hover:text-blue-800 font-medium"
              >
                {showReasoning ? 'Hide' : 'Show'} Reasoning Chain
              </button>

              {showReasoning && (
                <ThinkingChain reasoning={result.reasoning} />
              )}

              <div className="mt-8 flex gap-4">
                <button
                  onClick={() => setResult(null)}
                  className="px-6 py-3 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300"
                >
                  New Brainstorm
                </button>
              </div>
            </>
          )}
        </div>

        {/* Session History Sidebar */}
        <SessionHistory onLoadSession={(session) => setResult(session)} />
      </div>
    </div>
  );
}

export default App;
