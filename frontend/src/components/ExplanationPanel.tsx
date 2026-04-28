import type { ArrayFrame } from '@/types/algorithm'

interface Props {
  frame: ArrayFrame
  stepIndex: number
  totalSteps: number
}

export default function ExplanationPanel({ frame, stepIndex, totalSteps }: Props) {
  return (
    <div className="flex flex-col gap-2.5 h-full">
      {/* Step counter */}
      <div className="flex items-center justify-between">
        <span className="text-xs text-gray-400 dark:text-gray-500 uppercase tracking-widest">Step</span>
        <span className="text-sm font-bold text-indigo-500 dark:text-indigo-400">
          {stepIndex + 1} / {totalSteps}
        </span>
      </div>

      {/* Progress bar */}
      <div className="w-full bg-gray-200 dark:bg-gray-800 rounded-full h-1.5">
        <div
          className="bg-indigo-500 h-1.5 rounded-full transition-all duration-300"
          style={{ width: `${((stepIndex + 1) / totalSteps) * 100}%` }}
        />
      </div>

      {/* Explanation text */}
      <div className="bg-gray-100 dark:bg-gray-800/60 border border-gray-200 dark:border-gray-700 rounded-xl p-3 flex-1 min-h-[60px]">
        <p className="text-sm text-gray-800 dark:text-gray-100 leading-relaxed">{frame.explanation}</p>
      </div>

      {/* Pointer values */}
      {Object.keys(frame.pointers).length > 0 && (
        <div className="bg-gray-100/60 dark:bg-gray-800/40 border border-gray-200 dark:border-gray-700/50 rounded-xl p-2.5">
          <p className="text-xs text-gray-400 dark:text-gray-500 uppercase tracking-widest mb-1.5">Pointers</p>
          <div className="flex flex-wrap gap-2">
            {Object.entries(frame.pointers).map(([name, val]) => (
              <span
                key={name}
                className="px-2 py-1 rounded-md text-xs font-bold bg-gray-200 dark:bg-gray-700 text-indigo-600 dark:text-indigo-300"
              >
                {name} = {val}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Extra metadata (window sum, maxSum, hashmap, etc.) */}
      {frame.extra && Object.keys(frame.extra).length > 0 && (
        <div className="bg-gray-100/60 dark:bg-gray-800/40 border border-gray-200 dark:border-gray-700/50 rounded-xl p-2.5">
          <p className="text-xs text-gray-400 dark:text-gray-500 uppercase tracking-widest mb-1.5">State</p>
          <div className="flex flex-col gap-1.5">
            {Object.entries(frame.extra).map(([key, val]) => {
              const display =
                typeof val === 'object' ? JSON.stringify(val) : String(val)
              return (
                <div key={key} className="flex items-start gap-2 text-xs">
                  <span className="text-amber-600 dark:text-amber-400 font-bold min-w-[90px]">{key}:</span>
                  <span className="text-gray-700 dark:text-gray-300 break-all">{display}</span>
                </div>
              )
            })}
          </div>
        </div>
      )}
    </div>
  )
}
