import { useState } from 'react'
import { PATTERNS, type Problem } from '@/types/algorithm'

interface Props {
  onSelect: (problem: Problem) => void
  selectedId: string
}

export default function AlgorithmSelector({ onSelect, selectedId }: Props) {
  const [openPattern, setOpenPattern] = useState<string>(Object.keys(PATTERNS)[0])

  return (
    <div className="flex flex-col gap-1 overflow-y-auto max-h-full scrollbar-thin">
      {Object.entries(PATTERNS).map(([pattern, problems]) => (
        <div key={pattern}>
          {/* Pattern header */}
          <button
            onClick={() => setOpenPattern(openPattern === pattern ? '' : pattern)}
            className="w-full text-left px-3 py-2 rounded-lg text-xs font-bold uppercase tracking-widest text-gray-400 hover:text-gray-200 hover:bg-gray-800/60 transition-colors flex items-center justify-between"
          >
            <span>{pattern}</span>
            <svg
              xmlns="http://www.w3.org/2000/svg"
              className={`w-3 h-3 transition-transform ${openPattern === pattern ? 'rotate-180' : ''}`}
              viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2}
            >
              <path strokeLinecap="round" strokeLinejoin="round" d="m19 9-7 7-7-7" />
            </svg>
          </button>

          {/* Problems */}
          {openPattern === pattern && (
            <div className="ml-2 flex flex-col gap-0.5">
              {problems.map((p) => (
                <button
                  key={p.id}
                  onClick={() => onSelect(p)}
                  className={`text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                    selectedId === p.id
                      ? 'bg-indigo-600/30 text-indigo-200 border border-indigo-500/40'
                      : 'text-gray-400 hover:bg-gray-800/60 hover:text-gray-200'
                  }`}
                >
                  {p.label}
                </button>
              ))}
            </div>
          )}
        </div>
      ))}
    </div>
  )
}
