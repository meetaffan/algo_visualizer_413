import { useState } from 'react'
import type { Problem } from '@/types/algorithm'
import { ARRAY_PATTERNS, STRING_PATTERNS } from '@/types/algorithm'
import { useNavigate } from 'react-router-dom'
import ThemeToggle from '@/components/ThemeToggle'

type Tab = 'array' | 'string'

export default function Home() {
  const navigate = useNavigate()
  const [hoveredId, setHoveredId] = useState<string | null>(null)
  const [tab, setTab] = useState<Tab>('array')

  const patterns = tab === 'array' ? ARRAY_PATTERNS : STRING_PATTERNS
  const accentClass = tab === 'array'
    ? { text: 'text-indigo-500 dark:text-indigo-400', bg: 'bg-indigo-600', bgHover: 'bg-indigo-500' }
    : { text: 'text-amber-500 dark:text-amber-400', bg: 'bg-amber-600', bgHover: 'bg-amber-500' }

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-950 text-gray-900 dark:text-gray-100 flex flex-col transition-colors duration-200">
      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-800 px-8 py-5 flex items-center gap-3">
        <div className="w-8 h-8 rounded-lg bg-indigo-600 flex items-center justify-center font-bold text-sm text-white">
          AV
        </div>
        <h1 className="text-lg font-bold tracking-tight">Algo Visualizer</h1>
        <span className="text-xs text-gray-400 dark:text-gray-500 ml-auto mr-3">Arrays & Strings</span>
        <ThemeToggle />
      </header>

      {/* Hero */}
      <div className="px-8 py-10 border-b border-gray-200 dark:border-gray-800">
        <h2 className="text-3xl font-bold mb-2">
          Learn DSA{' '}
          <span className={accentClass.text}>step by step</span>
        </h2>
        <p className="text-gray-500 dark:text-gray-400 max-w-xl">
          Pick a pattern, choose a problem, and watch the algorithm execute frame by frame
          with live explanations, pointer tracking, and code highlighting.
        </p>
      </div>

      {/* Tab switch */}
      <div className="px-8 pt-6 pb-2 flex items-center gap-2">
        <button
          onClick={() => setTab('array')}
          className={`px-5 py-2 rounded-lg text-sm font-bold transition-all duration-200 ${
            tab === 'array'
              ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-200/40 dark:shadow-indigo-900/30'
              : 'bg-gray-200 dark:bg-gray-800 text-gray-500 dark:text-gray-400 hover:bg-gray-300 dark:hover:bg-gray-700'
          }`}
        >
          🔷 Arrays
          <span className="ml-2 text-xs opacity-70">
            {Object.values(ARRAY_PATTERNS).reduce((acc, v) => acc + v.length, 0)} problems
          </span>
        </button>
        <button
          onClick={() => setTab('string')}
          className={`px-5 py-2 rounded-lg text-sm font-bold transition-all duration-200 ${
            tab === 'string'
              ? 'bg-amber-600 text-white shadow-lg shadow-amber-200/40 dark:shadow-amber-900/30'
              : 'bg-gray-200 dark:bg-gray-800 text-gray-500 dark:text-gray-400 hover:bg-gray-300 dark:hover:bg-gray-700'
          }`}
        >
          🔶 Strings
          <span className="ml-2 text-xs opacity-70">
            {Object.values(STRING_PATTERNS).reduce((acc, v) => acc + v.length, 0)} problems
          </span>
        </button>
      </div>

      {/* Pattern grid — grouped by pattern */}
      <main className="flex-1 px-8 py-4 pb-12">
        <div className="flex flex-col gap-8">
          {Object.entries(patterns).map(([patternName, problems]) => (
            <section key={patternName}>
              {/* Pattern header */}
              <div className="flex items-center gap-3 mb-3">
                <h3 className={`text-sm font-bold uppercase tracking-widest ${accentClass.text}`}>
                  {patternName}
                </h3>
                <div className="flex-1 h-px bg-gray-200 dark:bg-gray-800" />
                <span className="text-xs text-gray-400 dark:text-gray-600">
                  {problems.length} problem{problems.length !== 1 ? 's' : ''}
                </span>
              </div>

              {/* Problem cards */}
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3">
                {problems.map((p: Problem) => (
                  <button
                    key={p.id}
                    onMouseEnter={() => setHoveredId(p.id)}
                    onMouseLeave={() => setHoveredId(null)}
                    onClick={() =>
                      navigate('/visualizer', { state: { problem: p } })
                    }
                    className={`text-left p-4 rounded-xl border transition-all duration-200 flex flex-col gap-1.5 ${
                      hoveredId === p.id
                        ? tab === 'array'
                          ? 'border-indigo-500/60 bg-indigo-100/60 dark:bg-indigo-600/10 shadow-lg shadow-indigo-200/40 dark:shadow-indigo-900/30'
                          : 'border-amber-500/60 bg-amber-100/60 dark:bg-amber-600/10 shadow-lg shadow-amber-200/40 dark:shadow-amber-900/30'
                        : 'border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900/50 hover:border-gray-300 dark:hover:border-gray-700'
                    }`}
                  >
                    <span className="text-sm font-semibold text-gray-900 dark:text-gray-100">{p.label}</span>
                    <div className="flex gap-1 mt-0.5 flex-wrap">
                      <span className={`text-[10px] px-1.5 py-0.5 rounded border ${
                        tab === 'array'
                          ? 'bg-indigo-50 dark:bg-indigo-500/10 text-indigo-600 dark:text-indigo-400 border-indigo-200 dark:border-indigo-500/30'
                          : 'bg-amber-50 dark:bg-amber-500/10 text-amber-600 dark:text-amber-400 border-amber-200 dark:border-amber-500/30'
                      }`}>
                        {p.category}
                      </span>
                      {p.needsTarget && (
                        <span className="text-[10px] px-1.5 py-0.5 rounded bg-rose-100 dark:bg-rose-500/20 text-rose-600 dark:text-rose-400 border border-rose-300 dark:border-rose-500/30">
                          target
                        </span>
                      )}
                      {p.needsK && (
                        <span className="text-[10px] px-1.5 py-0.5 rounded bg-cyan-100 dark:bg-cyan-500/20 text-cyan-600 dark:text-cyan-400 border border-cyan-300 dark:border-cyan-500/30">
                          k
                        </span>
                      )}
                      {p.needsStringInput && (
                        <span className="text-[10px] px-1.5 py-0.5 rounded bg-violet-100 dark:bg-violet-500/20 text-violet-600 dark:text-violet-400 border border-violet-300 dark:border-violet-500/30">
                          string
                        </span>
                      )}
                    </div>
                  </button>
                ))}
              </div>
            </section>
          ))}
        </div>
      </main>
    </div>
  )
}
