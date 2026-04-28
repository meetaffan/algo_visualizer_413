# Algo Visualizer — Setup & Run Guide

## Prerequisites

Install these tools first if you don't have them:

| Tool | Download |
|------|----------|
| **Node.js 20+** | https://nodejs.org |
| **Python 3.10+** | https://python.org |

---

## 1. Backend (FastAPI)

```powershell
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend runs at: **http://localhost:8000**  
Swagger docs: **http://localhost:8000/docs**

---

## 2. Frontend (React + Vite)

```powershell
cd frontend
npm install
npm run dev
```

Frontend runs at: **http://localhost:5173**

---

## Project Structure

```
algo_visualizer/
├── backend/
│   ├── main.py                  # FastAPI app entry point
│   ├── requirements.txt
│   ├── models/
│   │   └── schemas.py           # Pydantic: ArrayFrame, AlgorithmRequest, AlgorithmResponse
│   ├── routers/
│   │   └── algorithms.py        # All API endpoints
│   └── algorithms/
│       ├── two_pointers.py      # Two Sum II, Container With Most Water
│       ├── sliding_window.py    # Max Sum K, Longest Unique Subarray
│       ├── binary_search.py     # Binary Search, Find Min in Rotated
│       ├── prefix_sum.py        # Range Sum Query, Subarray Sum Equals K
│       ├── kadanes.py           # Max Subarray, Max Product Subarray
│       ├── sorting.py           # Bubble Sort, Merge Sort, Quick Sort
│       └── dutch_flag.py        # Sort Colors, Move Zeroes
│
└── frontend/
    └── src/
        ├── types/algorithm.ts   # TypeScript interfaces + problem registry
        ├── api/algorithmApi.ts  # Axios calls to FastAPI
        ├── hooks/useStepPlayer.ts  # Play/pause/step state machine
        ├── components/
        │   ├── ArrayVisualizer.tsx   # Animated bar chart (Framer Motion)
        │   ├── ExplanationPanel.tsx  # Step explanation + pointer values
        │   ├── CodeHighlight.tsx     # Pseudocode with active line highlight
        │   ├── StepControls.tsx      # Play/Pause/Prev/Next/Speed
        │   └── AlgorithmSelector.tsx # Pattern → Problem sidebar
        └── pages/
            ├── Home.tsx          # Problem grid landing page
            └── Visualizer.tsx    # Full visualizer with all panels
```

## Patterns Covered

| Pattern | Problems |
|---------|----------|
| Two Pointers | Two Sum II, Container With Most Water |
| Sliding Window | Max Sum Subarray of Size K, Longest Unique Subarray |
| Binary Search | Binary Search, Find Min in Rotated Sorted Array |
| Prefix Sum | Range Sum Query, Subarray Sum Equals K |
| Kadane's | Maximum Subarray, Maximum Product Subarray |
| Sorting | Bubble Sort, Merge Sort, Quick Sort |
| Dutch National Flag | Sort Colors, Move Zeroes |
