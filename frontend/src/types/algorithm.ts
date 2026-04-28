export interface ArrayFrame {
  step: number
  array: number[]
  pointers: Record<string, number>
  highlighted: number[]
  swapped: number[] | null
  window: number[] | null
  explanation: string
  code_line: number | null
  extra: Record<string, unknown> | null
}

export interface AlgorithmResponse {
  algorithm: string
  problem: string
  description: string
  pseudocode: string[]
  total_steps: number
  frames: ArrayFrame[]
}

export interface AlgorithmRequest {
  array: number[]
  target?: number
  k?: number
}

export interface Problem {
  id: string
  label: string
  endpoint: string
  pattern: string
  defaultArray: number[]
  defaultTarget?: number
  defaultK?: number
  needsTarget: boolean
  needsK: boolean
}

export const PATTERNS: Record<string, Problem[]> = {
  'Two Pointers': [
    {
      id: 'two-sum',
      label: 'Two Sum II',
      endpoint: '/api/two-pointers/two-sum',
      pattern: 'Two Pointers',
      defaultArray: [1, 3, 5, 7, 9, 11],
      defaultTarget: 10,
      needsTarget: true,
      needsK: false,
    },
    {
      id: 'container-water',
      label: 'Container With Most Water',
      endpoint: '/api/two-pointers/container-water',
      pattern: 'Two Pointers',
      defaultArray: [1, 8, 6, 2, 5, 4, 8, 3, 7],
      needsTarget: false,
      needsK: false,
    },
  ],
  'Sliding Window': [
    {
      id: 'max-sum-k',
      label: 'Max Sum Subarray of Size K',
      endpoint: '/api/sliding-window/max-sum-k',
      pattern: 'Sliding Window',
      defaultArray: [2, 1, 5, 1, 3, 2],
      defaultK: 3,
      needsTarget: false,
      needsK: true,
    },
    {
      id: 'longest-unique',
      label: 'Longest Subarray Without Repeating',
      endpoint: '/api/sliding-window/longest-unique',
      pattern: 'Sliding Window',
      defaultArray: [2, 1, 5, 2, 3, 2, 1, 4],
      needsTarget: false,
      needsK: false,
    },
  ],
  'Binary Search': [
    {
      id: 'binary-search',
      label: 'Binary Search',
      endpoint: '/api/binary-search/search',
      pattern: 'Binary Search',
      defaultArray: [1, 3, 5, 7, 9, 11, 13],
      defaultTarget: 7,
      needsTarget: true,
      needsK: false,
    },
    {
      id: 'find-min-rotated',
      label: 'Find Min in Rotated Sorted Array',
      endpoint: '/api/binary-search/find-min-rotated',
      pattern: 'Binary Search',
      defaultArray: [4, 5, 6, 7, 0, 1, 2],
      needsTarget: false,
      needsK: false,
    },
  ],
  'Prefix Sum': [
    {
      id: 'range-sum',
      label: 'Range Sum Query',
      endpoint: '/api/prefix-sum/range-sum',
      pattern: 'Prefix Sum',
      defaultArray: [3, 0, 6, 4, 2, 7, 1],
      needsTarget: false,
      needsK: false,
    },
    {
      id: 'subarray-sum-k',
      label: 'Subarray Sum Equals K',
      endpoint: '/api/prefix-sum/subarray-sum-k',
      pattern: 'Prefix Sum',
      defaultArray: [1, 1, 1, 2, 1, 3],
      defaultTarget: 3,
      needsTarget: true,
      needsK: false,
    },
  ],
  "Kadane's": [
    {
      id: 'max-subarray',
      label: 'Maximum Subarray',
      endpoint: '/api/kadanes/max-subarray',
      pattern: "Kadane's",
      defaultArray: [-2, 1, -3, 4, -1, 2, 1, -5, 4],
      needsTarget: false,
      needsK: false,
    },
    {
      id: 'max-product',
      label: 'Maximum Product Subarray',
      endpoint: '/api/kadanes/max-product',
      pattern: "Kadane's",
      defaultArray: [2, 3, -2, 4, -1],
      needsTarget: false,
      needsK: false,
    },
  ],
  Sorting: [
    {
      id: 'bubble-sort',
      label: 'Bubble Sort',
      endpoint: '/api/sorting/bubble-sort',
      pattern: 'Sorting',
      defaultArray: [5, 3, 8, 1, 9, 2, 7, 4, 6],
      needsTarget: false,
      needsK: false,
    },
    {
      id: 'merge-sort',
      label: 'Merge Sort',
      endpoint: '/api/sorting/merge-sort',
      pattern: 'Sorting',
      defaultArray: [5, 3, 8, 1, 9, 2, 7, 4],
      needsTarget: false,
      needsK: false,
    },
    {
      id: 'quick-sort',
      label: 'Quick Sort',
      endpoint: '/api/sorting/quick-sort',
      pattern: 'Sorting',
      defaultArray: [5, 3, 8, 1, 9, 2, 7, 4],
      needsTarget: false,
      needsK: false,
    },
  ],
  'Dutch National Flag': [
    {
      id: 'sort-colors',
      label: 'Sort Colors (0s, 1s, 2s)',
      endpoint: '/api/dutch-flag/sort-colors',
      pattern: 'Dutch National Flag',
      defaultArray: [2, 0, 2, 1, 1, 0, 2, 1, 0],
      needsTarget: false,
      needsK: false,
    },
    {
      id: 'move-zeroes',
      label: 'Move Zeroes',
      endpoint: '/api/dutch-flag/move-zeroes',
      pattern: 'Dutch National Flag',
      defaultArray: [0, 1, 0, 3, 12, 0, 5],
      needsTarget: false,
      needsK: false,
    },
  ],
}
