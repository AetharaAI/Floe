interface Props {
  reasoning: string;
}

export function ThinkingChain({ reasoning }: Props) {
  return (
    <div className="mt-6 bg-gray-50 rounded-lg p-6">
      <h3 className="text-lg font-semibold mb-4 text-gray-800">
        Reasoning Chain
      </h3>
      <pre className="whitespace-pre-wrap text-sm text-gray-700 font-mono overflow-x-auto">
        {reasoning}
      </pre>
    </div>
  );
}
