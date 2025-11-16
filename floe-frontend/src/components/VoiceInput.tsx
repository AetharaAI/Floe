import { useState, useRef } from 'react';

interface Props {
  onTranscriptReady: (transcript: string) => void;
  isProcessing?: boolean;
}

export function VoiceInput({ onTranscriptReady, isProcessing = false }: Props) {
  const [isRecording, setIsRecording] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [audioLevel, setAudioLevel] = useState(0);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const audioChunksRef = useRef<Blob[]>([]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];

      // Visualize audio level
      const audioContext = new AudioContext();
      const analyser = audioContext.createAnalyser();
      const source = audioContext.createMediaStreamSource(stream);
      source.connect(analyser);
      analyser.fftSize = 256;
      const dataArray = new Uint8Array(analyser.frequencyBinCount);

      const updateLevel = () => {
        if (isRecording) {
          analyser.getByteFrequencyData(dataArray);
          const average = dataArray.reduce((a, b) => a + b) / dataArray.length;
          setAudioLevel(average);
          requestAnimationFrame(updateLevel);
        }
      };

      mediaRecorder.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/wav' });
        await transcribeAudio(audioBlob);
        stream.getTracks().forEach((track) => track.stop());
      };

      mediaRecorder.start();
      setIsRecording(true);
      updateLevel();
    } catch (error) {
      console.error('Failed to start recording:', error);
      alert('Microphone access denied or unavailable');
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      setAudioLevel(0);
    }
  };

  const transcribeAudio = async (audioBlob: Blob) => {
    try {
      const formData = new FormData();
      formData.append('audio', audioBlob, 'recording.wav');

      const response = await fetch('http://localhost:8000/api/v2/transcribe', {
        method: 'POST',
        body: formData,
      });

      if (response.ok) {
        const data = await response.json();
        const cleanedTranscript = data.cleaned || data.transcript;
        setTranscript(cleanedTranscript);
        onTranscriptReady(cleanedTranscript);
      } else {
        throw new Error('Transcription failed');
      }
    } catch (error) {
      console.error('Transcription error:', error);
      alert('Failed to transcribe audio. Make sure MINIMAX_API_KEY is configured.');
    }
  };

  return (
    <div className="bg-gradient-to-br from-purple-50 to-pink-50 rounded-lg p-6 mb-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-4">
        🎤 Stream of Consciousness
      </h3>

      <div className="space-y-4">
        {/* Recording button */}
        <div className="flex items-center justify-center">
          <button
            onClick={isRecording ? stopRecording : startRecording}
            disabled={isProcessing}
            className={`relative w-24 h-24 rounded-full transition-all duration-300 ${
              isRecording
                ? 'bg-red-500 hover:bg-red-600 scale-110'
                : 'bg-purple-600 hover:bg-purple-700'
            } disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center`}
          >
            {isRecording ? (
              <>
                <div className="absolute inset-0 rounded-full bg-red-400 animate-ping opacity-75"></div>
                <span className="relative text-white text-3xl">⏹</span>
              </>
            ) : (
              <span className="text-white text-3xl">🎤</span>
            )}
          </button>
        </div>

        {/* Status */}
        <div className="text-center">
          {isRecording ? (
            <p className="text-red-600 font-medium animate-pulse">
              Recording... Speak your thoughts freely
            </p>
          ) : transcript ? (
            <p className="text-green-600 font-medium">✓ Transcription complete</p>
          ) : (
            <p className="text-gray-600">Click to start recording</p>
          )}
        </div>

        {/* Audio level visualizer */}
        {isRecording && (
          <div className="flex items-center gap-1 justify-center">
            {[...Array(20)].map((_, i) => (
              <div
                key={i}
                className="w-1 bg-purple-600 rounded-full transition-all duration-100"
                style={{
                  height: `${Math.max(4, (audioLevel / 255) * 40 * Math.random())}px`,
                }}
              ></div>
            ))}
          </div>
        )}

        {/* Transcript preview */}
        {transcript && (
          <div className="mt-4 p-4 bg-white rounded-lg border border-purple-200">
            <p className="text-sm text-gray-600 mb-2 font-medium">Transcribed:</p>
            <p className="text-gray-800 italic">"{transcript}"</p>
          </div>
        )}

        {/* Tips */}
        <div className="mt-4 p-3 bg-purple-100 rounded-lg">
          <p className="text-xs text-purple-800">
            <strong>Tip:</strong> Just talk naturally. Say everything that comes to mind.
            Don't filter. This is your creative flow state - let it pour out!
          </p>
        </div>
      </div>
    </div>
  );
}
