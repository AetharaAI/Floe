import { useState, useEffect } from 'react';

interface CreativityMode {
  id: string;
  name: string;
  description: string;
}

interface Props {
  selectedMode: string;
  onModeChange: (mode: string) => void;
  onGetInspiration?: () => void;
}

export function CreativityModeSelector({ selectedMode, onModeChange, onGetInspiration }: Props) {
  const [modes, setModes] = useState<CreativityMode[]>([]);
  const [showDetails, setShowDetails] = useState(false);

  useEffect(() => {
    loadCreativityModes();
  }, []);

  const loadCreativityModes = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v2/creativity-modes');
      const data = await response.json();
      setModes(data);
    } catch (error) {
      console.error('Failed to load creativity modes:', error);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow p-6 mb-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-gray-800">Creativity Mode</h3>
        <button
          onClick={() => setShowDetails(!showDetails)}
          className="text-sm text-blue-600 hover:text-blue-800"
        >
          {showDetails ? 'Hide' : 'Show'} All Modes
        </button>
      </div>

      <div className="space-y-3">
        {/* Quick mode selector */}
        <div className="grid grid-cols-3 gap-2">
          <button
            onClick={() => onModeChange('balanced')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
              selectedMode === 'balanced'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            ⚖️ Balanced
          </button>
          <button
            onClick={() => onModeChange('divergent')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
              selectedMode === 'divergent'
                ? 'bg-purple-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            🌟 Divergent
          </button>
          <button
            onClick={() => onModeChange('rapid_fire')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition ${
              selectedMode === 'rapid_fire'
                ? 'bg-orange-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            ⚡ Rapid Fire
          </button>
        </div>

        {/* Detailed mode selector */}
        {showDetails && (
          <div className="border-t pt-4 mt-4">
            <div className="grid grid-cols-2 gap-3">
              {modes.map((mode) => (
                <button
                  key={mode.id}
                  onClick={() => onModeChange(mode.id)}
                  className={`p-3 rounded-lg text-left transition ${
                    selectedMode === mode.id
                      ? 'bg-blue-50 border-2 border-blue-500'
                      : 'bg-gray-50 border-2 border-transparent hover:border-gray-300'
                  }`}
                >
                  <div className="font-medium text-gray-900">{mode.name}</div>
                  <div className="text-xs text-gray-600 mt-1">{mode.description}</div>
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Inspiration button */}
        {onGetInspiration && (
          <button
            onClick={onGetInspiration}
            className="w-full mt-3 px-4 py-2 bg-gradient-to-r from-pink-500 to-purple-500 text-white rounded-lg hover:from-pink-600 hover:to-purple-600 transition font-medium"
          >
            ✨ Get Random Inspiration Spark
          </button>
        )}
      </div>

      {/* Mode description */}
      {selectedMode && (
        <div className="mt-4 p-3 bg-blue-50 rounded-lg">
          <p className="text-sm text-blue-800">
            <strong>Active Mode:</strong>{' '}
            {modes.find((m) => m.id === selectedMode)?.name || selectedMode}
          </p>
          <p className="text-xs text-blue-600 mt-1">
            {modes.find((m) => m.id === selectedMode)?.description}
          </p>
        </div>
      )}
    </div>
  );
}
