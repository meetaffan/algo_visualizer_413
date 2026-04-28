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
  string_array: string[] | null
}

export interface AlgorithmResponse {
  algorithm: string
  problem: string
  description: string
  pseudocode: string[]
  total_steps: number
  frames: ArrayFrame[]
  category: 'array' | 'string'
}

export interface AlgorithmRequest {
  array: number[]
  target?: number
  k?: number
  string_input?: string
  string_input2?: string
}

export interface Problem {
  id: string
  label: string
  endpoint: string
  pattern: string
  category: 'array' | 'string'
  defaultArray: number[]
  defaultTarget?: number
  defaultK?: number
  defaultString?: string
  defaultString2?: string
  needsTarget: boolean
  needsK: boolean
  needsStringInput: boolean
  needsStringInput2: boolean
}

// ══════════════════════════════════════════════════════════════════════════════
// 🔷 ARRAY PATTERNS + PROBLEMS
// ══════════════════════════════════════════════════════════════════════════════

export const ARRAY_PATTERNS: Record<string, Problem[]> = {
  'Two Pointers': [
    {
      id: 'two-sum-ii', label: 'Two Sum II (Sorted)',
      endpoint: '/api/two-pointers/two-sum', pattern: 'Two Pointers', category: 'array',
      defaultArray: [1, 3, 5, 7, 9, 11], defaultTarget: 10,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'container-water', label: 'Container With Most Water',
      endpoint: '/api/two-pointers/container-water', pattern: 'Two Pointers', category: 'array',
      defaultArray: [1, 8, 6, 2, 5, 4, 8, 3, 7],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'three-sum', label: '3Sum',
      endpoint: '/api/two-pointers/three-sum', pattern: 'Two Pointers', category: 'array',
      defaultArray: [-1, 0, 1, 2, -1, -4],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Sliding Window': [
    {
      id: 'max-sum-k', label: 'Max Sum Subarray of Size K',
      endpoint: '/api/sliding-window/max-sum-k', pattern: 'Sliding Window', category: 'array',
      defaultArray: [2, 1, 5, 1, 3, 2], defaultK: 3,
      needsTarget: false, needsK: true, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'longest-subarray-sum-k', label: 'Longest Subarray with Sum K',
      endpoint: '/api/sliding-window/longest-subarray-sum-k', pattern: 'Sliding Window', category: 'array',
      defaultArray: [1, 2, 3, 1, 1, 1, 1], defaultTarget: 3,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Prefix Sum': [
    {
      id: 'subarray-sum-k', label: 'Subarray Sum Equals K',
      endpoint: '/api/prefix-sum/subarray-sum-k', pattern: 'Prefix Sum', category: 'array',
      defaultArray: [1, 1, 1, 2, 1, 3], defaultTarget: 3,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'product-except-self', label: 'Product of Array Except Self',
      endpoint: '/api/prefix-sum/product-except-self', pattern: 'Prefix Sum', category: 'array',
      defaultArray: [1, 2, 3, 4],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  "Kadane's Algorithm": [
    {
      id: 'max-subarray', label: 'Maximum Subarray',
      endpoint: '/api/kadanes/max-subarray', pattern: "Kadane's Algorithm", category: 'array',
      defaultArray: [-2, 1, -3, 4, -1, 2, 1, -5, 4],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Binary Search': [
    {
      id: 'binary-search', label: 'Binary Search',
      endpoint: '/api/binary-search/search', pattern: 'Binary Search', category: 'array',
      defaultArray: [1, 3, 5, 7, 9, 11, 13], defaultTarget: 7,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'search-rotated', label: 'Search in Rotated Sorted Array',
      endpoint: '/api/binary-search/search-rotated', pattern: 'Binary Search', category: 'array',
      defaultArray: [4, 5, 6, 7, 0, 1, 2], defaultTarget: 0,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Sorting + Greedy': [
    {
      id: 'merge-intervals', label: 'Merge Intervals',
      endpoint: '/api/sorting-greedy/merge-intervals', pattern: 'Sorting + Greedy', category: 'array',
      defaultArray: [1, 3, 2, 6, 8, 10, 15, 18],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'meeting-rooms', label: 'Meeting Rooms',
      endpoint: '/api/sorting-greedy/meeting-rooms', pattern: 'Sorting + Greedy', category: 'array',
      defaultArray: [0, 30, 5, 10, 15, 20],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'In-place Manipulation': [
    {
      id: 'move-zeroes', label: 'Move Zeroes',
      endpoint: '/api/in-place/move-zeroes', pattern: 'In-place Manipulation', category: 'array',
      defaultArray: [0, 1, 0, 3, 12, 0, 5],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'rotate-array', label: 'Rotate Array',
      endpoint: '/api/in-place/rotate-array', pattern: 'In-place Manipulation', category: 'array',
      defaultArray: [1, 2, 3, 4, 5, 6, 7], defaultK: 3,
      needsTarget: false, needsK: true, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Hashing': [
    {
      id: 'two-sum-hash', label: 'Two Sum',
      endpoint: '/api/hashing/two-sum', pattern: 'Hashing', category: 'array',
      defaultArray: [2, 7, 11, 15], defaultTarget: 9,
      needsTarget: true, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'contains-duplicate', label: 'Contains Duplicate',
      endpoint: '/api/hashing/contains-duplicate', pattern: 'Hashing', category: 'array',
      defaultArray: [1, 2, 3, 1, 5, 6],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
  ],

  'Matrix': [
    {
      id: 'spiral-matrix', label: 'Spiral Matrix',
      endpoint: '/api/matrix/spiral-matrix', pattern: 'Matrix', category: 'array',
      defaultArray: [1, 2, 3, 4, 5, 6, 7, 8, 9], defaultK: 3,
      needsTarget: false, needsK: true, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'set-matrix-zeroes', label: 'Set Matrix Zeroes',
      endpoint: '/api/matrix/set-matrix-zeroes', pattern: 'Matrix', category: 'array',
      defaultArray: [1, 1, 1, 1, 0, 1, 1, 1, 1], defaultK: 3,
      needsTarget: false, needsK: true, needsStringInput: false, needsStringInput2: false,
    },
  ],
}

// ══════════════════════════════════════════════════════════════════════════════
// 🔶 STRING PATTERNS + PROBLEMS
// ══════════════════════════════════════════════════════════════════════════════

export const STRING_PATTERNS: Record<string, Problem[]> = {
  'Two Pointers': [
    {
      id: 'valid-palindrome', label: 'Valid Palindrome',
      endpoint: '/api/string/two-pointers/valid-palindrome', pattern: 'Two Pointers', category: 'string',
      defaultArray: [], defaultString: 'racecar',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
    {
      id: 'reverse-string', label: 'Reverse String',
      endpoint: '/api/string/two-pointers/reverse-string', pattern: 'Two Pointers', category: 'string',
      defaultArray: [], defaultString: 'hello',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],

  'Sliding Window': [
    {
      id: 'longest-substring', label: 'Longest Substring Without Repeating',
      endpoint: '/api/string/sliding-window/longest-substring', pattern: 'Sliding Window', category: 'string',
      defaultArray: [], defaultString: 'abcabcbb',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
    {
      id: 'min-window-substring', label: 'Minimum Window Substring',
      endpoint: '/api/string/sliding-window/min-window-substring', pattern: 'Sliding Window', category: 'string',
      defaultArray: [], defaultString: 'ADOBECODEBANC', defaultString2: 'ABC',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: true,
    },
  ],

  'Hashing (Frequency Count)': [
    {
      id: 'valid-anagram', label: 'Valid Anagram',
      endpoint: '/api/string/hashing/valid-anagram', pattern: 'Hashing (Frequency Count)', category: 'string',
      defaultArray: [], defaultString: 'anagram', defaultString2: 'nagaram',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: true,
    },
    {
      id: 'group-anagrams', label: 'Group Anagrams',
      endpoint: '/api/string/hashing/group-anagrams', pattern: 'Hashing (Frequency Count)', category: 'string',
      defaultArray: [], defaultString: 'eat,tea,tan,ate,nat,bat',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],

  'Expand Around Center': [
    {
      id: 'longest-palindromic', label: 'Longest Palindromic Substring',
      endpoint: '/api/string/palindrome/longest-palindromic', pattern: 'Expand Around Center', category: 'string',
      defaultArray: [], defaultString: 'babad',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],

  'Stack-Based': [
    {
      id: 'valid-parentheses', label: 'Valid Parentheses',
      endpoint: '/api/string/stack/valid-parentheses', pattern: 'Stack-Based', category: 'string',
      defaultArray: [], defaultString: '({[]})',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
    {
      id: 'decode-string', label: 'Decode String',
      endpoint: '/api/string/stack/decode-string', pattern: 'Stack-Based', category: 'string',
      defaultArray: [], defaultString: '3[a2[c]]',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],

  'Backtracking': [
    {
      id: 'permutations', label: 'Permutations',
      endpoint: '/api/string/backtracking/permutations', pattern: 'Backtracking', category: 'array',
      defaultArray: [1, 2, 3],
      needsTarget: false, needsK: false, needsStringInput: false, needsStringInput2: false,
    },
    {
      id: 'letter-combinations', label: 'Letter Combinations of Phone Number',
      endpoint: '/api/string/backtracking/letter-combinations', pattern: 'Backtracking', category: 'string',
      defaultArray: [], defaultString: '23',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],

  'Greedy': [
    {
      id: 'partition-labels', label: 'Partition Labels',
      endpoint: '/api/string/greedy/partition-labels', pattern: 'Greedy', category: 'string',
      defaultArray: [], defaultString: 'ababcbacadefegdehijhklij',
      needsTarget: false, needsK: false, needsStringInput: true, needsStringInput2: false,
    },
  ],
}

// Combined for backward compat and sidebar usage
export const ALL_PATTERNS: Record<string, Problem[]> = {
  ...Object.fromEntries(
    Object.entries(ARRAY_PATTERNS).map(([k, v]) => [`🔷 ${k}`, v])
  ),
  ...Object.fromEntries(
    Object.entries(STRING_PATTERNS).map(([k, v]) => [`🔶 ${k}`, v])
  ),
}
