import { useState, useEffect } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { PATTERNS, type Problem } from '@/types/algorithm'
import { useStepPlayer } from '@/hooks/useStepPlayer'
import AlgorithmSelector from '@/components/AlgorithmSelector'
import ArrayVisualizer from '@/components/ArrayVisualizer'
import ExplanationPanel from '@/components/ExplanationPanel'
import StepControls from '@/components/StepControls'
import CodeHighlight from '@/components/CodeHighlight'

const DEFAULT_PROBLEM = Object.values(PATTERNS)[0][0]

export default function Visualizer() {
  const location = useLocation()
  const navigate = useNavigate()
  const [problem, setProblem] = useState<Problem>(
    (location.state as { problem: Problem })?.problem ?? DEFAULT_PROBLEM,
  )

  // Input state
  const [arrayInput, setArrayInput] = useState(problem.defaultArray.join(', '))
  const [targetInput, setTargetInput] = useState(
    problem.defaultTarget !== undefined ? String(problem.defaultTarget) : '',
  )
  const [kInput, setKInput] = useState(
    problem.defaultK !== undefined ? String(problem.defaultK) : '3',
  )

  // When problem changes, reset inputs to defaults
  useEffect(() => {
    setArrayInput(problem.defaultArray.join(', '))
    setTargetInput(problem.defaultTarget !== undefined ? String(problem.defaultTarget) : '')
    setKInput(problem.defaultK !== undefined ? String(problem.defaultK) : '3')
  }, [problem.id])

  function parseArray(): number[] {
    return arrayInput
      .split(/[\s,]+/)
      .map((s) => parseInt(s, 10))
      .filter((n) => !isNaN(n))
  }

  const request = {
    array: parseArray(),
    ...(problem.needsTarget ? { target: parseInt(targetInput, 10) } : {}),
    ...(problem.needsK ? { k: parseInt(kInput, 10) } : {}),
  }

  const player = useStepPlayer({
    endpoint: problem.endpoint,
    request,
  })

  function handleProblemSelect(p: Problem) {
    setProblem(p)
  }

  const maxVal = player.currentFrame
    ? Math.max(...player.currentFrame.array.map(Math.abs), 1)
    : 1

  return (
    <div className="min-h-screen bg-gray-950 text-gray-100 flex flex-col">
      {/* Top bar */}
      <header className="border-b border-gray-800 px-6 py-3 flex items-center gap-3 flex-shrink-0">
        <button
          onClick={() => navigate('/')}
          className="text-gray-400 hover:text-gray-200 transition-colors text-sm flex items-center gap-1.5"
        >
          ← Back
        </button>
        <div className="h-4 w-px bg-gray-700" />
        <span className="text-xs text-indigo-400 font-bold uppercase tracking-widest">
          {problem.pattern}
        </span>
        <span className="text-gray-500 text-xs">›</span>
        <span className="text-sm font-semibold">{problem.label}</span>
      </header>

      <div className="flex flex-1 overflow-hidden">
        {/* ── Left sidebar: algorithm selector ── */}
        <aside className="w-56 flex-shrink-0 border-r border-gray-800 p-3 overflow-y-auto hidden lg:flex flex-col">
          <p className="text-[10px] uppercase tracking-widest text-gray-600 mb-2 px-1">
            Problems
          </p>
          <AlgorithmSelector onSelect={handleProblemSelect} selectedId={problem.id} />
        </aside>

        {/* ── Main content ── */}
        <main className="flex-1 flex flex-col overflow-hidden">
          {/* Description */}
          <div className="border-b border-gray-800 px-6 py-3 bg-gray-900/30">
            <p className="text-xs text-gray-400">{player.data?.description ?? '…'}</p>
          </div>

          {/* Input controls */}
          <div className="border-b border-gray-800 px-6 py-3 flex flex-wrap items-end gap-4 bg-gray-900/20">
            <div className="flex flex-col gap-1">
              <label className="text-[10px] uppercase tracking-widest text-gray-500">
                Array (comma or space separated)
              </label>
              <input
                value={arrayInput}
                onChange={(e) => setArrayInput(e.target.value)}
                className="bg-gray-800 border border-gray-700 rounded-lg px-3 py-1.5 text-sm text-gray-100 w-64 focus:border-indigo-500 outline-none"
                placeholder="e.g. 1, 3, 5, 7, 9"
              />
            </div>
            {problem.needsTarget && (
              <div className="flex flex-col gap-1">
                <label className="text-[10px] uppercase tracking-widest text-gray-500">
                  Target
                </label>
                <input
                  value={targetInput}
                  onChange={(e) => setTargetInput(e.target.value)}
                  className="bg-gray-800 border border-gray-700 rounded-lg px-3 py-1.5 text-sm text-gray-100 w-24 focus:border-indigo-500 outline-none"
                  type="number"
                />
              </div>
            )}
            {problem.needsK && (
              <div className="flex flex-col gap-1">
                <label className="text-[10px] uppercase tracking-widest text-gray-500">
                  Window Size (k)
                </label>
                <input
                  value={kInput}
                  onChange={(e) => setKInput(e.target.value)}
                  className="bg-gray-800 border border-gray-700 rounded-lg px-3 py-1.5 text-sm text-gray-100 w-20 focus:border-indigo-500 outline-none"
                  type="number"
                  min={1}
                />
              </div>
            )}
            <button
              onClick={player.reload}
              className="px-4 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-sm font-semibold transition-colors"
            >
              Run
            </button>
          </div>

          {/* Visualizer + explanation split */}
          <div className="flex-1 flex overflow-hidden">
            {/* Visualizer area */}
            <div className="flex-1 flex flex-col gap-4 p-6 overflow-auto">
              {player.loading && (
                <div className="flex-1 flex items-center justify-center">
                  <div className="w-8 h-8 rounded-full border-2 border-indigo-500 border-t-transparent animate-spin" />
                </div>
              )}
              {player.error && (
                <div className="rounded-xl border border-red-700 bg-red-900/20 p-4 text-red-400 text-sm">
                  {player.error}
                </div>
              )}
              {!player.loading && !player.error && player.currentFrame && (
                <>
                  <ArrayVisualizer frame={player.currentFrame} maxValue={maxVal} />
                  <StepControls
                    isPlaying={player.isPlaying}
                    currentStep={player.currentStep}
                    totalSteps={player.data?.total_steps ?? 1}
                    speed={player.speed}
                    onPlay={player.play}
                    onPause={player.pause}
                    onNext={player.next}
                    onPrev={player.prev}
                    onReset={player.reset}
                    onSpeedChange={player.setSpeed}
                  />
                  {player.data && (
                    <CodeHighlight
                      pseudocode={player.data.pseudocode}
                      activeLine={player.currentFrame.code_line}
                    />
                  )}
                </>
              )}
            </div>

            {/* Right explanation panel */}
            <aside className="w-80 flex-shrink-0 border-l border-gray-800 p-5 overflow-y-auto hidden xl:flex flex-col">
              {player.currentFrame && player.data && (
                <ExplanationPanel
                  frame={player.currentFrame}
                  stepIndex={player.currentStep}
                  totalSteps={player.data.total_steps}
                />
              )}
            </aside>
          </div>
        </main>
      </div>
    </div>
  )
}
