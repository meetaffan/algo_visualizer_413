interface Props {
  pseudocode: string[]
  activeLine: number | null
}

export default function CodeHighlight({ pseudocode, activeLine }: Props) {
  return (
    <div className="bg-gray-900 border border-gray-700 rounded-xl overflow-hidden">
      <div className="flex items-center gap-2 px-4 py-2 bg-gray-800 border-b border-gray-700">
        <div className="w-3 h-3 rounded-full bg-red-500/70" />
        <div className="w-3 h-3 rounded-full bg-yellow-500/70" />
        <div className="w-3 h-3 rounded-full bg-green-500/70" />
        <span className="ml-2 text-xs text-gray-500">pseudocode</span>
      </div>
      <div className="p-3 text-xs leading-relaxed overflow-x-auto">
        {pseudocode.map((line, i) => (
          <div
            key={i}
            className={`px-2 py-0.5 rounded transition-colors duration-200 whitespace-pre ${
              i === activeLine
                ? 'bg-indigo-500/30 text-indigo-200 font-bold'
                : 'text-gray-400'
            }`}
          >
            <span className="select-none text-gray-600 mr-3">{i + 1}</span>
            {line || '\u00A0'}
          </div>
        ))}
      </div>
    </div>
  )
}
