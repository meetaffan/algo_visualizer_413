import { useState } from 'react'
import { ARRAY_PATTERNS, STRING_PATTERNS, type Problem } from '@/types/algorithm'

interface Props {
  onSelect: (problem: Problem) => void
  selectedId: string
}

export default function AlgorithmSelector({ onSelect, selectedId }: Props) {
  const [openPattern, setOpenPattern] = useState<string>('')

  // Determine which section the selected problem is in
  const selectedCategory = (() => {
    for (const problems of Object.values(ARRAY_PATTERNS)) {
      if (problems.some((p) => p.id === selectedId)) return 'array'
    }
    return 'string'
  })()

  const sections = [
    { key: 'array', label: '🔷 Arrays', patterns: ARRAY_PATTERNS, color: 'indigo' },
    { key: 'string', label: '🔶 Strings', patterns: STRING_PATTERNS, color: 'amber' },
  ] as const

  return (
    <div className="flex flex-col gap-0.5 overflow-y-auto max-h-full scrollbar-thin">
      {sections.map((section) => (
        <div key={section.key}>
          {/* Section header */}
          <div className="px-3 py-2 mt-2 first:mt-0">
            <span className={`text-[10px] font-bold uppercase tracking-widest ${
              section.key === 'array'
                ? 'text-indigo-500 dark:text-indigo-400'
                : 'text-amber-500 dark:text-amber-400'
            }`}>
              {section.label}
            </span>
          </div>

          {Object.entries(section.patterns).map(([pattern, problems]) => (
            <div key={`${section.key}-${pattern}`}>
              {/* Pattern header */}
              <button
                onClick={() =>
                  setOpenPattern(
                    openPattern === `${section.key}-${pattern}` ? '' : `${section.key}-${pattern}`,
                  )
                }
                className="w-full text-left px-3 py-1.5 rounded-lg text-[11px] font-bold uppercase tracking-wider text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 hover:bg-gray-200/60 dark:hover:bg-gray-800/60 transition-colors flex items-center justify-between"
              >
                <span>{pattern}</span>
                <div className="flex items-center gap-1.5">
                  <span className="text-[9px] text-gray-400 dark:text-gray-600 font-normal">
                    {problems.length}
                  </span>
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    className={`w-3 h-3 transition-transform ${
                      openPattern === `${section.key}-${pattern}` ? 'rotate-180' : ''
                    }`}
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path strokeLinecap="round" strokeLinejoin="round" d="m19 9-7 7-7-7" />
                  </svg>
                </div>
              </button>

              {/* Problems */}
              {openPattern === `${section.key}-${pattern}` && (
                <div className="ml-2 flex flex-col gap-0.5">
                  {problems.map((p) => (
                    <button
                      key={p.id}
                      onClick={() => onSelect(p)}
                      className={`text-left px-3 py-1.5 rounded-lg text-xs transition-colors ${
                        selectedId === p.id
                          ? section.key === 'array'
                            ? 'bg-indigo-100 dark:bg-indigo-600/30 text-indigo-700 dark:text-indigo-200 border border-indigo-300 dark:border-indigo-500/40'
                            : 'bg-amber-100 dark:bg-amber-600/30 text-amber-700 dark:text-amber-200 border border-amber-300 dark:border-amber-500/40'
                          : 'text-gray-500 dark:text-gray-400 hover:bg-gray-200/60 dark:hover:bg-gray-800/60 hover:text-gray-700 dark:hover:text-gray-200'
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
      ))}
    </div>
  )
}
