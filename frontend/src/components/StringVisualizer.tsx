import { motion } from 'framer-motion'
import type { ArrayFrame } from '@/types/algorithm'

interface Props {
  frame: ArrayFrame
}

const POINTER_COLORS: Record<string, string> = {
  left: '#6366f1',
  right: '#f59e0b',
  i: '#ec4899',
  center: '#22c55e',
  start: '#6366f1',
  end: '#f59e0b',
  digit: '#22c55e',
}

function getCellColor(index: number, frame: ArrayFrame): string {
  if (frame.swapped?.includes(index)) return 'rgba(249, 115, 22, 0.4)'       // orange
  if (frame.highlighted.includes(index)) return 'rgba(245, 158, 11, 0.35)'   // amber
  if (frame.window && index >= frame.window[0] && index <= frame.window[1])
    return 'rgba(129, 140, 248, 0.25)'                                        // purple
  return 'transparent'
}

function getCellBorder(index: number, frame: ArrayFrame): string {
  if (frame.swapped?.includes(index)) return '2px solid #f97316'
  if (frame.highlighted.includes(index)) return '2px solid #f59e0b'
  if (frame.window && index >= frame.window[0] && index <= frame.window[1])
    return '2px solid #818cf8'
  return '2px solid var(--cell-border, #d1d5db)'
}

export default function StringVisualizer({ frame }: Props) {
  const chars = frame.string_array ?? []

  // Build pointer → index map
  const pointersByIndex: Record<number, string[]> = {}
  for (const [name, idx] of Object.entries(frame.pointers)) {
    if (idx >= 0 && idx < chars.length) {
      if (!pointersByIndex[idx]) pointersByIndex[idx] = []
      pointersByIndex[idx].push(name)
    }
  }

  return (
    <div className="w-full overflow-x-auto pb-2">
      <div className="flex items-start justify-center gap-0.5 min-w-max mx-auto px-4">
        {chars.map((char, idx) => {
          const ptrs = pointersByIndex[idx] ?? []
          const bg = getCellColor(idx, frame)
          const border = getCellBorder(idx, frame)

          return (
            <div key={idx} className="flex flex-col items-center gap-0.5">
              {/* Pointer labels above */}
              <div className="flex flex-col items-center min-h-[28px] justify-end">
                {ptrs.map((p) => (
                  <span
                    key={p}
                    className="text-[10px] font-bold px-1 py-0.5 rounded"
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

              {/* Character cell */}
              <motion.div
                layout
                animate={{ backgroundColor: bg, borderColor: border }}
                transition={{ type: 'spring', stiffness: 300, damping: 25 }}
                className="w-10 h-10 rounded-lg flex items-center justify-center font-mono text-lg font-bold text-gray-800 dark:text-gray-100"
                style={{
                  border,
                  backgroundColor: bg,
                  ['--cell-border' as string]: 'rgb(var(--cell-b, 209 213 219))',
                }}
              >
                {char}
              </motion.div>

              {/* Index label */}
              <span className="text-[10px] text-gray-400 dark:text-gray-600">{idx}</span>
            </div>
          )
        })}
      </div>

      {/* Stack display if present in extra */}
      {frame.extra && 'stack' in frame.extra && (
        <div className="mt-4 flex items-center gap-2 justify-center">
          <span className="text-xs text-gray-400 dark:text-gray-500 uppercase tracking-widest">Stack:</span>
          <div className="flex gap-1">
            {(frame.extra.stack as string[]).map((item, i) => (
              <span
                key={i}
                className="px-2 py-1 rounded-md text-xs font-bold bg-indigo-100 dark:bg-indigo-600/30 text-indigo-700 dark:text-indigo-300 border border-indigo-300 dark:border-indigo-500/40"
              >
                {typeof item === 'string' ? item : JSON.stringify(item)}
              </span>
            ))}
            {(frame.extra.stack as string[]).length === 0 && (
              <span className="text-xs text-gray-400 dark:text-gray-500 italic">empty</span>
            )}
          </div>
        </div>
      )}
    </div>
  )
}
