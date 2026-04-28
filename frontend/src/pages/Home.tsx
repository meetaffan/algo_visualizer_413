import { useState } from 'react'
import type { Problem } from '@/types/algorithm'
import { PATTERNS } from '@/types/algorithm'
import { useNavigate } from 'react-router-dom'

export default function Home() {
  const navigate = useNavigate()
  const [hoveredId, setHoveredId] = useState<string | null>(null)

  return (
    <div className="min-h-screen bg-gray-950 text-gray-100 flex flex-col">
      {/* Header */}
      <header className="border-b border-gray-800 px-8 py-5 flex items-center gap-3">
        <div className="w-8 h-8 rounded-lg bg-indigo-600 flex items-center justify-center font-bold text-sm">
          AV
        </div>
        <h1 className="text-lg font-bold tracking-tight">Algo Visualizer</h1>
        <span className="text-xs text-gray-500 ml-auto">Arrays & Patterns</span>
      </header>

      {/* Hero */}
      <div className="px-8 py-10 border-b border-gray-800">
        <h2 className="text-3xl font-bold mb-2">
          Learn DSA{' '}
          <span className="text-indigo-400">step by step</span>
        </h2>
        <p className="text-gray-400 max-w-xl">
          Pick a pattern, choose a problem, and watch the algorithm execute frame by frame
          with live explanations, pointer tracking, and pseudocode highlighting.
        </p>
      </div>

      {/* Pattern grid */}
      <main className="flex-1 px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {Object.entries(PATTERNS).flatMap(([, problems]) =>
            problems.map((p: Problem) => (
              <button
                key={p.id}
                onMouseEnter={() => setHoveredId(p.id)}
                onMouseLeave={() => setHoveredId(null)}
                onClick={() =>
                  navigate('/visualizer', { state: { problem: p } })
                }
                className={`text-left p-5 rounded-xl border transition-all duration-200 flex flex-col gap-2 ${
                  hoveredId === p.id
                    ? 'border-indigo-500/60 bg-indigo-600/10 shadow-lg shadow-indigo-900/30'
                    : 'border-gray-800 bg-gray-900/50 hover:border-gray-700'
                }`}
              >
                <span className="text-xs font-bold uppercase tracking-widest text-indigo-400">
                  {p.pattern}
                </span>
                <span className="text-sm font-semibold text-gray-100">{p.label}</span>
                <div className="flex gap-1 mt-1 flex-wrap">
                  {p.needsTarget && (
                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-400 border border-amber-500/30">
                      target
                    </span>
                  )}
                  {p.needsK && (
                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-cyan-500/20 text-cyan-400 border border-cyan-500/30">
                      window size k
                    </span>
                  )}
                </div>
              </button>
            )),
          )}
        </div>
      </main>
    </div>
  )
}
