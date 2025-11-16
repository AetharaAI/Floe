import { useState } from 'react';

interface Props {
  ideas: string[];
  onRefine: (prompt: string) => void;
  costEstimate: number;
  tokensUsed: number;
}

export function IdeaList({ ideas, onRefine, costEstimate, tokensUsed }: Props) {
  const [refinementPrompt, setRefinementPrompt] = useState('');
  const [showRefine, setShowRefine] = useState(false);

  const handleRefine = () => {
    if (refinementPrompt.trim()) {
      onRefine(refinementPrompt);
      setRefinementPrompt('');
      setShowRefine(false);
    }
  };

  const quickRefinements = [
    "Expand on idea #1 with more technical details",
    "Combine ideas #2 and #3",
    "Make all ideas more beginner-friendly",
    "Add implementation timelines to each idea"
  ];

  return (
    <div className="bg-white rounded-xl shadow-lg p-8 max-w-6xl mx-auto">
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-2xl font-bold text-gray-900">
          Generated Ideas
        </h2>
        <div className="text-sm text-gray-500">
          {tokensUsed.toLocaleString()} tokens • ${costEstimate.toFixed(4)}
        </div>
      </div>

      <div className="space-y-6">
        {ideas.map((idea, i) => (
          <div
            key={i}
            className="p-6 border-2 border-gray-200 rounded-lg hover:border-blue-300 transition"
          >
            <div className="prose max-w-none">
              <div className="whitespace-pre-wrap text-gray-800">
                {idea}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Refinement Section */}
      <div className="mt-8 border-t pt-6">
        <button
          onClick={() => setShowRefine(!showRefine)}
          className="text-blue-600 hover:text-blue-800 font-medium mb-4"
        >
          {showRefine ? 'Hide' : 'Show'} Refinement Options
        </button>

        {showRefine && (
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-3">
              {quickRefinements.map((quick, i) => (
                <button
                  key={i}
                  onClick={() => onRefine(quick)}
                  className="px-4 py-2 text-sm bg-gray-100 rounded-lg hover:bg-gray-200 text-left"
                >
                  {quick}
                </button>
              ))}
            </div>

            <div className="flex gap-3">
              <input
                type="text"
                value={refinementPrompt}
                onChange={(e) => setRefinementPrompt(e.target.value)}
                placeholder="Custom refinement (e.g., 'Make idea #3 more technical')"
                className="flex-1 px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
              />
              <button
                onClick={handleRefine}
                disabled={!refinementPrompt.trim()}
                className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-300"
              >
                Refine
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
