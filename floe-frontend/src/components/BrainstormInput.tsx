import { useState } from 'react';

interface Props {
  onSubmit: (prompt: string, numIdeas: number) => void;
}

export function BrainstormInput({ onSubmit }: Props) {
  const [prompt, setPrompt] = useState('');
  const [numIdeas, setNumIdeas] = useState(5);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (prompt.trim().length >= 10) {
      onSubmit(prompt, numIdeas);
    }
  };

  const examples = [
    "New monetization strategies for AetherStudio",
    "Features to make AetherOS more developer-friendly",
    "Ways to integrate AetherGrid with existing agent frameworks",
    "Creative use cases for Mini-Flux in the marketplace",
    "Improvements for Aletheia Flux research capabilities"
  ];

  return (
    <div className="bg-white rounded-xl shadow-lg p-8 max-w-4xl mx-auto">
      <h2 className="text-2xl font-semibold mb-6 text-gray-800">
        What would you like to brainstorm?
      </h2>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="e.g., 'New features for AetherOS that improve developer experience'"
            className="w-full h-32 p-4 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none resize-none"
            minLength={10}
          />
          <p className="text-sm text-gray-500 mt-2">
            Minimum 10 characters • {prompt.length} characters
          </p>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Number of ideas
          </label>
          <select
            value={numIdeas}
            onChange={(e) => setNumIdeas(Number(e.target.value))}
            className="px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
          >
            <option value={3}>3 ideas</option>
            <option value={5}>5 ideas</option>
            <option value={7}>7 ideas</option>
            <option value={10}>10 ideas</option>
          </select>
        </div>

        <button
          type="submit"
          disabled={prompt.trim().length < 10}
          className="w-full px-6 py-4 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition"
        >
          Generate Ideas with Floe
        </button>
      </form>

      <div className="mt-8">
        <p className="text-sm font-medium text-gray-600 mb-3">
          Try these prompts:
        </p>
        <div className="space-y-2">
          {examples.map((ex, i) => (
            <button
              key={i}
              onClick={() => setPrompt(ex)}
              className="block w-full text-left px-4 py-2 text-sm bg-gray-50 rounded-lg hover:bg-gray-100 transition"
            >
              "{ex}"
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
