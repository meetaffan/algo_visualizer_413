import { motion } from 'framer-motion'
import type { ArrayFrame } from '@/types/algorithm'

interface Props {
  frame: ArrayFrame
  maxValue?: number
}

const POINTER_COLORS: Record<string, string> = {
  left: '#6366f1',   // indigo
  right: '#f59e0b',  // amber
  mid: '#22c55e',    // green
  i: '#ec4899',      // pink
  j: '#06b6d4',      // cyan
  'j+1': '#8b5cf6',  // violet
  start: '#6366f1',
  end: '#f59e0b',
  pivot: '#ef4444',
  low: '#6366f1',
  high: '#f59e0b',
  insertPos: '#22c55e',
  k: '#f97316',
}

function getBarColor(
  index: number,
  frame: ArrayFrame,
): string {
  if (frame.swapped?.includes(index)) return '#f97316'       // orange – swap
  if (frame.highlighted.includes(index)) return '#f59e0b'    // amber – active
  if (frame.window && index >= frame.window[0] && index <= frame.window[1])
    return '#818cf8'                                          // purple – window
  return '#4f46e5'                                           // indigo – default
}

export default function ArrayVisualizer({ frame, maxValue }: Props) {
  const arr = frame.array
  const max = maxValue ?? Math.max(...arr.map(Math.abs), 1)

  // build pointer → index map (multiple pointers can share index)
  const pointersByIndex: Record<number, string[]> = {}
  for (const [name, idx] of Object.entries(frame.pointers)) {
    if (idx >= 0 && idx < arr.length) {
      if (!pointersByIndex[idx]) pointersByIndex[idx] = []
      pointersByIndex[idx].push(name)
    }
  }

  const BAR_HEIGHT = 240 // max bar height in px

  return (
    <div className="w-full overflow-x-auto pb-2">
      <div className="flex items-end justify-center gap-1.5 min-w-max mx-auto px-4">
        {arr.map((val, idx) => {
          const absVal = Math.abs(val)
          const heightPct = max > 0 ? (absVal / max) * BAR_HEIGHT : 8
          const barColor = getBarColor(idx, frame)
          const ptrs = pointersByIndex[idx] ?? []

          return (
            <div key={idx} className="flex flex-col items-center gap-0.5">
              {/* pointer labels above bar */}
              <div className="flex flex-col items-center min-h-[48px] justify-end">
                {ptrs.map((p) => (
                  <span
                    key={p}
                    className="text-xs font-bold px-1 py-0.5 rounded"
                    style={{
                      color: POINTER_COLORS[p] ?? '#a5b4fc',
                      border: `1px solid ${POINTER_COLORS[p] ?? '#a5b4fc'}`,
                      lineHeight: 1,
                    }}
                  >
                    {p}
                  </span>
                ))}
              </div>

              {/* animated bar */}
              <motion.div
                layout
                key={`bar-${idx}`}
                animate={{
                  height: heightPct,
                  backgroundColor: barColor,
                }}
                transition={{ type: 'spring', stiffness: 300, damping: 25 }}
                className="w-10 rounded-t-md flex items-end justify-center"
                style={{ minHeight: 8 }}
              />

              {/* value label */}
              <span className="text-xs text-gray-600 dark:text-gray-400 mt-0.5">{val}</span>

              {/* index label */}
              <span className="text-[10px] text-gray-400 dark:text-gray-600">{idx}</span>
            </div>
          )
        })}
      </div>
    </div>
  )
}
