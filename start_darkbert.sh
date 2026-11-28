#!/usr/bin/env bash
# start_darkbert.sh — start (or restart) the DarkBERT live service.
#
# RECONSTRUCTION, NOT THE ORIGINAL FILE.
# The original lived only in the Simular Box at /workspace/start_darkbert.sh
# and was lost when the Box hibernated (wallet empty, deletion ~2026-12-01);
# its contents could not be pulled out. This file was rewritten 2026-11-28
# to match the original's verified behaviour, from the sources below.
# Do NOT treat it as a byte-identical copy.
#
# VERIFIED from sources:
# - Safe to rerun: if the health check passes, it exits without touching
#   the running server; if the health check fails, it (re)starts it.
# - The server runs in a tmux session named "darkbert" — the script was
#   rewritten to tmux after nohup-launched processes died unreliably in
#   the Box (2026-11-08). Do NOT switch it back to nohup.
# - Server: /workspace/darkbert_server.py, FastAPI + uvicorn, listening
#   on 127.0.0.1:8000, run from the Box venv /workspace/darkbert-venv
#   (FastAPI 0.162.2, uvicorn 0.54.0).
# - Health check: curl http://127.0.0.1:8000/health must return
#   {"status": "ok", "model": "s2w-ai/DarkBERT", ...}.
# Sources: ~/memory/2026-11-08.md (live-service entry) and the keepalive
# logs in ~/workspace/goals/darkbert-live-service/hidden_files/.
#
# ASSUMED (not pinned down by any surviving source):
# - The exact wait/retry loop and its timeouts (60 s of 2 s polls).
# - That the script cd's to /workspace and calls the venv's uvicorn
#   binary directly. The session name, host, port and health endpoint
#   are verified; the shell mechanics around them are reconstructed.
#
# Usage: ./start_darkbert.sh   (run from anywhere; it cd's to /workspace)
# Exit 0: service healthy (already running, or started and healthy).
# Exit 1: service could not be brought up (see output; check the tmux
#         session with: tmux attach -t darkbert)

set -euo pipefail

cd /workspace

HOST="127.0.0.1"
PORT="8000"
HEALTH_URL="http://${HOST}:${PORT}/health"
SESSION="darkbert"
VENV_BIN="/workspace/darkbert-venv/bin"

if curl -fsS -m 5 "${HEALTH_URL}" >/dev/null 2>&1; then
    echo "DarkBERT service already healthy at ${HEALTH_URL}"
    exit 0
fi

echo "DarkBERT service not healthy — (re)starting in tmux session '${SESSION}'..."
tmux kill-session -t "${SESSION}" 2>/dev/null || true
tmux new-session -d -s "${SESSION}" \
    "${VENV_BIN}/uvicorn darkbert_server:app --host ${HOST} --port ${PORT}"

# Wait up to ~60 s for the health check to pass (the model takes a
# while to load on first start).
for _ in $(seq 1 30); do
    sleep 2
    if curl -fsS -m 5 "${HEALTH_URL}" >/dev/null 2>&1; then
        echo "DarkBERT service healthy at ${HEALTH_URL}"
        exit 0
    fi
done

echo "ERROR: DarkBERT service did not become healthy within 60 s." >&2
echo "Check the server log with: tmux attach -t ${SESSION}" >&2
exit 1
