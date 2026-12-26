#!/usr/bin/env bash
set -euo pipefail

# YWave cURL quickstart (2026-12-26):
#   - Seedance 2.6 Flash      (model-392400771926196214, 720P 0.12 cr/s ≈ $0.023/s)
#   - Seedance 2.6 Full Saver (model-1797839494588339, 5.00 cr/run ≈ $0.032/s @ 30s, 30 ref imgs + 10 ref vids)
#   - Meta Muse Video 2       (model-394873088030400010, 720P 4-30s Native Synced Audio — flat 1.90 cr / ~$0.37)
#   - HappyWan Special        (model-388373234946412546, 10-45s, 480P 0.12 / 720P 0.18 / 1080P 0.30 cr/s)
#   - PixVerse V7             (model-1797423901545409, 10-60s, 1080P 0.345 cr/s ~62% off)
#   - Kling 4.5               (model-390902319505469232, 480P draft 0.184/s -> 1080P 0.6325/s)
#
# Overseas / Global servers: use English White-Label REST Gateway https://studio.imzyw.com/api/open/v1
# Domestic China servers:    https://yw.ljvideo.cn (/api/open/v1, /api/compat/v1, /api/compat/v3)
#
# Safe by default: prints commands without spending credits.
# Run with YWAVE_EXECUTE=1 YWAVE_API_KEY=... to send live requests.

VOLC_BASE="${YWAVE_VOLC_BASE:-https://yw.ljvideo.cn/api/compat/v3}"
NEWAPI_BASE="${YWAVE_NEWAPI_BASE:-https://yw.ljvideo.cn/api/compat/v1}"
KEY="${YWAVE_API_KEY:-your_api_key_here}"

cat <<EOF
# 1. List live models via Volcengine Ark compatible endpoint
curl -sS "${VOLC_BASE}/models" \\
  -H "Authorization: Bearer \${YWAVE_API_KEY}"

# 2. Seedance 2.6 Flash (720P, ¥0.115/s, model-392400771926196214) via /api/compat/v3
curl -sS -X POST "${VOLC_BASE}/contents/generations/tasks" \\
  -H "Authorization: Bearer \${YWAVE_API_KEY}" \\
  -H "Idempotency-Key: sd26-curl-\$(date +%s)" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "model-392400771926196214",
    "content": [
      {"type": "text", "text": "Slow dolly-in shot of a ceramic coffee mug on a sunlit wooden desk, 720p"}
    ]
  }'

# 3. HappyWan Special (10-45s, 720P ¥0.161/s, model-388373234946412546) via /api/compat/v1
curl -sS -X POST "${NEWAPI_BASE}/videos/generations" \\
  -H "Authorization: Bearer \${YWAVE_API_KEY}" \\
  -H "Idempotency-Key: happywan-curl-\$(date +%s)" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "model-388373234946412546",
    "prompt": "Continuous 20-second drone orbit around a futuristic coastal observatory at sunset, 720p",
    "duration": 20,
    "resolution": "720p"
  }'
EOF

if [[ "${YWAVE_EXECUTE:-0}" == "1" ]]; then
  if [[ "$KEY" == "your_api_key_here" || -z "$KEY" ]]; then
    echo "Set YWAVE_API_KEY before running with YWAVE_EXECUTE=1" >&2
    exit 1
  fi
  echo "--- Fetching live model list ---"
  curl -fsS "${VOLC_BASE}/models" -H "Authorization: Bearer ${KEY}" | head -c 1000
  echo ""
fi
