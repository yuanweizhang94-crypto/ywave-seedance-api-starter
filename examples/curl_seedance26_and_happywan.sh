#!/usr/bin/env bash
set -euo pipefail

# YWave cURL quickstart (2026-12-23):
#   - Seedance 2.6 Flash      (model-392400771926196214, ¥0.115/s)   via /api/compat/v3
#   - Seedance 2.6 Super Deal (model-1797839494588339, ¥5.175/run, 30 ref imgs + 10 ref vids)
#   - HappyWan Special        (model-388373234946412546, 10-45s)     via /api/compat/v1
#   - PixVerse V7             (model-1797423901545409, 10-60s, 1080P ¥0.345/s ~62% off)
#   - Kling 4.5               (model-390902319505469232, 480P draft ¥0.184/s -> 1080P ¥0.6325/s)
#   - Banana 3 (香蕉 3)       (model-1796815661017002, 1K ¥0.345 / 2K ¥0.46 / 4K ¥0.69)
#
# Overseas servers: swap https://yw.ljvideo.cn -> https://api.lingjingcz.com
# Verify exact task paths & optional fields at https://yw.ljvideo.cn/api-docs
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
