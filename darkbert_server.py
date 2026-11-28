#!/usr/bin/env python3
"""DarkBERT live service — FastAPI fill-mask server.

RECONSTRUCTION, NOT THE ORIGINAL FILE.
The original lived only in the Simular Box at /workspace/darkbert_server.py
and was lost when the Box hibernated (wallet empty, deletion ~2026-12-01);
its contents could not be pulled out. This file was rewritten 2026-11-28
to match the original's verified behaviour, from the sources below.
Do NOT treat it as a byte-identical copy.

VERIFIED from sources (behaviour reproduced exactly):
- Model: s2w-ai/DarkBERT, loaded once at startup as RobertaForMaskedLM
  (torch CPU in the Box; 202/202 weights). Gated repo — needs a Hugging
  Face login with access (the Box had ~/.cache/huggingface/token); no
  token is stored in this file.
- Listened on 127.0.0.1:8000 (FastAPI 0.162.2 + uvicorn 0.54.0, in the
  Box venv /workspace/darkbert-venv). Usable only inside the Box
  (Box desktop browser, or via Muse in chat); no public link was verified.
- Endpoints in the final running server: GET / (web UI), GET /health,
  POST /fill-mask. An early draft had an /embed stub; the final server
  did NOT provide embeddings, and it did NOT serve the NER model
  (POST /ner was planned but never added to the Box service — the NER
  model ProximalReaper/darkbert-ner went to the Hugging Face Space
  instead). This service is fill-mask only.
- GET /health returned exactly:
  {"status": "ok", "model": "s2w-ai/DarkBERT",
   "mask_token": "<mask>", "device": "cpu"}
  (verified dozens of times by curl in the keep-alive logs).
- RoBERTa/DarkBERT requires the literal token <mask>, not [MASK].
- Verified live predictions (2026-11-08):
  "RagnarLocker, LockBit, and REvil are types of <mask>"
      -> ransomware 0.4952 in 0.31s
  "The ransomware group demanded payment in <mask>"
      -> bitcoin 0.4231 in 0.07s
  Sources: ~/memory/2026-11-08.md (live-service entry), GOAL.md and the
  keepalive logs in ~/workspace/goals/darkbert-live-service/hidden_files/,
  and the Gradio app in ~/workspace/darkbert-live/app.py (same model,
  same fill-mask pipeline usage).

ASSUMED (not pinned down by any surviving source — marked ASSUMPTION):
- POST /fill-mask request/response JSON shape. Reconstructed as
  {"text": "...<mask>...", "top_k": 5} ->
  {"text": ..., "predictions": [{"token_str", "score", "sequence"} ...],
   "time_seconds": ...}. The field names mirror the Hugging Face
  fill-mask pipeline output keys (token_str / score / sequence) that
  the original test script and the Space app both used, and the shape
  reproduces the verified runs (top token + score + elapsed seconds).
- The GET / web UI HTML (a minimal form posting to /fill-mask).
  The original had a web UI, but its exact markup was not recorded.
- The 400 error shape for text without <mask>.

Run with: /workspace/darkbert-venv/bin/uvicorn darkbert_server:app \
             --host 127.0.0.1 --port 8000
(or ./start_darkbert.sh, which starts it in a tmux session named
"darkbert" and restarts it if the health check fails).
"""

import time

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from transformers import AutoModelForMaskedLM, AutoTokenizer, pipeline

MODEL_ID = "s2w-ai/DarkBERT"
MASK_TOKEN = "<mask>"
HOST = "127.0.0.1"
PORT = 8000

app = FastAPI(title="DarkBERT Live", version="1.0.0")

_pipe = None


def _load_pipe():
    """Load the model once (verified: the original loaded it once at startup)."""
    global _pipe
    if _pipe is None:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
        model = AutoModelForMaskedLM.from_pretrained(MODEL_ID)
        _pipe = pipeline("fill-mask", model=model, tokenizer=tokenizer, device=-1)
    return _pipe


# Load at import so uvicorn serves only after the model is ready;
# a failed load kills the process and the health check then fails,
# which is what start_darkbert.sh keys its restart on.
_load_pipe()


@app.get("/health")
def health():
    """Verified response shape — keep it byte-identical."""
    return {
        "status": "ok",
        "model": MODEL_ID,
        "mask_token": MASK_TOKEN,
        "device": "cpu",
    }


class FillMaskRequest(BaseModel):
    text: str
    top_k: int = 5


@app.post("/fill-mask")
def fill_mask(req: FillMaskRequest):
    # ASSUMPTION: request/response shape (see module docstring).
    if MASK_TOKEN not in req.text:
        raise HTTPException(
            status_code=400,
            detail=f"Text must contain the mask token {MASK_TOKEN}.",
        )
    started = time.time()
    results = _load_pipe()(req.text, top_k=req.top_k)
    return {
        "text": req.text,
        "predictions": [
            {
                "token_str": r["token_str"],
                "score": r["score"],
                "sequence": r["sequence"],
            }
            for r in results
        ],
        "time_seconds": round(time.time() - started, 2),
    }


# ASSUMPTION: minimal web UI (the original had one; its markup was not recorded).
INDEX_HTML = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>DarkBERT Live</title></head>
<body>
<h1>DarkBERT Live</h1>
<p>Ask DarkBERT to guess a missing word. Put <code>&lt;mask&gt;</code> where the word goes.</p>
<form id="f">
  <textarea id="text" rows="3" cols="80">RagnarLocker, LockBit, and REvil are types of &lt;mask&gt;.</textarea><br>
  <label>Top predictions: <input id="top_k" type="number" value="5" min="1" max="10"></label>
  <button type="submit">Predict</button>
</form>
<pre id="out"></pre>
<script>
document.getElementById("f").addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = document.getElementById("text").value;
  const top_k = parseInt(document.getElementById("top_k").value, 10);
  const r = await fetch("/fill-mask", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({text, top_k}),
  });
  document.getElementById("out").textContent =
    JSON.stringify(await r.json(), null, 2);
});
</script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def index():
    return INDEX_HTML
