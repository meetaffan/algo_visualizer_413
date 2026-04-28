/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      colors: {
        accent: '#6366f1',
        highlight: '#f59e0b',
        success: '#22c55e',
        danger: '#ef4444',
        swap: '#f97316',
        window: '#818cf8',
      },
    },
  },
  plugins: [],
}
