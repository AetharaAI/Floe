import { useState } from 'react';
import { BrainstormInput } from './components/BrainstormInput';
import { IdeaList } from './components/IdeaList';
import { ThinkingChain } from './components/ThinkingChain';
import { SessionHistory } from './components/SessionHistory';
import { LoadingSpinner } from './components/LoadingSpinner';
import { CreativityModeSelector } from './components/CreativityModeSelector';
import { VoiceInput } from './components/VoiceInput';
import { brainstormAPI } from './api/client';

interface BrainstormResult {
  session_id: string;
  ideas: string[];
  reasoning: string;
  cost_estimate: number;
  tokens_used: number;
  model: string;
  creativity_mode?: string;
  inspiration_used?: string;
  web_context?: string;
}

function App() {
  const [result, setResult] = useState<BrainstormResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showReasoning, setShowReasoning] = useState(false);

  // Enhanced features state
  const [creativityMode, setCreativityMode] = useState('balanced');
  const [useVoice, setUseVoice] = useState(false);
  const [voiceTranscript, setVoiceTranscript] = useState('');
  const [enableWebResearch, setEnableWebResearch] = useState(true);
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [inspiration, setInspiration] = useState<string | null>(null);

  const handleBrainstorm = async (prompt: string, numIdeas: number = 5) => {
    setLoading(true);
    setError(null);

    try {
      const data = await brainstormAPI.createEnhanced({
        prompt,
        numIdeas,
        creativityMode,
        enableWebResearch,
        isVoiceInput: useVoice,
        voiceTranscript: useVoice ? voiceTranscript : undefined,
      });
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
      const data = await brainstormAPI.createEnhanced({
        prompt: refinementPrompt,
        sessionId: result.session_id,
        creativityMode,
        enableWebResearch,
      });
      setResult(data);
    } catch (err: any) {
      setError(err.message || 'Failed to refine ideas');
    } finally {
      setLoading(false);
    }
  };

  const handleGetInspiration = async () => {
    try {
      const data = await brainstormAPI.getInspiration();
      setInspiration(data.inspiration);
      setTimeout(() => setInspiration(null), 5000); // Clear after 5s
    } catch (error) {
      console.error('Failed to get inspiration:', error);
    }
  };

  const handleVoiceTranscriptReady = (transcript: string) => {
    setVoiceTranscript(transcript);
    setUseVoice(true);
  };

  const handleCreateMindMap = async () => {
    if (!result) return;

    try {
      const data = await brainstormAPI.createMindMap(result.session_id);
      if (data.available && data.board_url) {
        window.open(data.board_url, '_blank');
      } else {
        alert(data.message || 'Mind map feature requires Miro configuration');
      }
    } catch (error: any) {
      alert(error.message || 'Failed to create mind map');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <header className="text-center mb-8">
          <h1 className="text-6xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent mb-3">
            Floe
          </h1>
          <p className="text-xl text-gray-700 font-medium">
            Flow-State Creative Brainstorm Agent
          </p>
          <p className="text-sm text-gray-600 mt-2">
            Powered by Kimi K2-Thinking + MiniMax Voice • Built by AetherPro Technologies
          </p>

          {/* Feature toggles */}
          <div className="mt-4 flex items-center justify-center gap-4">
            <button
              onClick={() => setShowAdvanced(!showAdvanced)}
              className="px-4 py-2 bg-white rounded-lg shadow hover:shadow-md transition text-sm font-medium text-gray-700"
            >
              {showAdvanced ? '🎨 Simple Mode' : '⚡ Advanced Mode'}
            </button>
            <label className="flex items-center gap-2 text-sm text-gray-700">
              <input
                type="checkbox"
                checked={enableWebResearch}
                onChange={(e) => setEnableWebResearch(e.target.checked)}
                className="rounded"
              />
              🌐 Web Research
            </label>
          </div>
        </header>

        {/* Inspiration banner */}
        {inspiration && (
          <div className="max-w-4xl mx-auto mb-6 p-4 bg-gradient-to-r from-pink-400 to-purple-500 text-white rounded-lg shadow-lg animate-pulse">
            <p className="text-center font-medium">✨ Inspiration: {inspiration}</p>
          </div>
        )}

        {/* Main Content */}
        <div className="max-w-6xl mx-auto">
          {!result && !loading && (
            <>
              {showAdvanced && (
                <>
                  <CreativityModeSelector
                    selectedMode={creativityMode}
                    onModeChange={setCreativityMode}
                    onGetInspiration={handleGetInspiration}
                  />
                  <VoiceInput
                    onTranscriptReady={handleVoiceTranscriptReady}
                    isProcessing={loading}
                  />
                </>
              )}
              <BrainstormInput onSubmit={handleBrainstorm} />
            </>
          )}

          {loading && (
            <LoadingSpinner message={`Floe is thinking in ${creativityMode} mode...`} />
          )}

          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
              <p className="text-red-800">{error}</p>
            </div>
          )}

          {result && !loading && (
            <>
              {/* Mode and context info */}
              <div className="bg-white rounded-lg shadow p-4 mb-6">
                <div className="flex items-center justify-between flex-wrap gap-4">
                  <div className="flex items-center gap-4">
                    <span className="text-sm text-gray-600">
                      <strong>Mode:</strong> {result.creativity_mode || 'balanced'}
                    </span>
                    {result.web_context && (
                      <span className="text-sm text-green-600">✓ Web Research Active</span>
                    )}
                  </div>
                  <button
                    onClick={handleCreateMindMap}
                    className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition text-sm font-medium"
                  >
                    🗺️ Create Mind Map
                  </button>
                </div>
                {result.inspiration_used && (
                  <div className="mt-3 p-3 bg-pink-50 rounded-lg">
                    <p className="text-sm text-pink-800">
                      <strong>Inspiration Used:</strong> {result.inspiration_used}
                    </p>
                  </div>
                )}
              </div>

              <IdeaList
                ideas={result.ideas}
                onRefine={handleRefine}
                costEstimate={result.cost_estimate}
                tokensUsed={result.tokens_used}
              />

              <div className="flex gap-4 mt-6">
                <button
                  onClick={() => setShowReasoning(!showReasoning)}
                  className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition font-medium"
                >
                  {showReasoning ? 'Hide' : 'Show'} Reasoning Chain
                </button>
                <button
                  onClick={() => setResult(null)}
                  className="px-6 py-3 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 transition font-medium"
                >
                  New Brainstorm
                </button>
              </div>

              {showReasoning && (
                <ThinkingChain reasoning={result.reasoning} />
              )}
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
