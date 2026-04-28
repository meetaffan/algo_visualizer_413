#!/bin/bash

# ─── Algo Visualizer — Start Both Servers ───

cleanup() {
  echo ""
  echo "🛑 Shutting down..."
  kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
  wait $BACKEND_PID $FRONTEND_PID 2>/dev/null
  echo "✅ All servers stopped."
  exit 0
}

trap cleanup SIGINT SIGTERM

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"

# ── Backend (FastAPI) ──
echo "🚀 Starting backend..."
cd "$ROOT_DIR/backend"
python3 -m pip install -q -r requirements.txt
python3 -m uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!

# ── Frontend (React + Vite) ──
echo "🚀 Starting frontend..."
cd "$ROOT_DIR/frontend"
npm install --silent
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Both servers running:"
echo "   Backend  → http://localhost:8000"
echo "   Frontend → http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop both."

wait
