# YWave in One-API / New-API / Dify / Coze / n8n (2026-12-26)

YWave provides a Global English White-Label REST Gateway (`https://studio.imzyw.com/api/open/v1`) for overseas servers, alongside three compatible protocols on `https://yw.ljvideo.cn` for China direct deployments.

## 1. Endpoints & Headers

| Client | Base URL (Global / Overseas) | Base URL (China Direct) | Auth Header |
| :--- | :--- | :--- | :--- |
| **Dify / Coze / n8n (HTTP Node)** | `https://studio.imzyw.com/api/open/v1` | `https://yw.ljvideo.cn/api/open/v1` | `X-API-Key: <YWAVE_API_KEY>` *(or `Authorization: Bearer`)* |
| **One-API / New-API Channel** | Use HTTP Node → `https://studio.imzyw.com/api/open/v1` | `https://yw.ljvideo.cn/api/compat/v1` | `Authorization: Bearer <YWAVE_API_KEY>` |
| **Volcengine Ark Seedance SDK** | Use REST → `https://studio.imzyw.com/api/open/v1` | `https://yw.ljvideo.cn/api/compat/v3` | `Authorization: Bearer <YWAVE_API_KEY>` |

## 2. Dify / Coze / n8n HTTP Request Node Setup

1. **Discover live models**: Call `GET {BASE_URL}/models` with your key first to get current `id` (`model-<digits>`), and verify model status before batch jobs.
2. **Submit with idempotency**: Set `Idempotency-Key: dify-{{workflow_run_id}}-shot1` (or `n8n-{{ $execution.id }}-shot1`) so transient HTTP timeouts never cause double charges.
3. **Async Polling Loop**: HTTP 200 only means the task was queued (`data.id`). Poll `GET {BASE_URL}/runs/{id}` every 10–15 seconds in n8n (or 4–5 seconds in Python/Node workers) until `data.status == "SUCCESS"`.
4. **24-Hour Persistence**: Generated outputs are stored for 24 hours after `SUCCESS`. Download and persist to your own R2 / S3 / OSS immediately.

## 3. Popular Verified Model IDs (2026-12-26)

- `model-392400771926196214` — Seedance 2.6 Flash Per-Second (`720P 0.12 cr/s ≈ $0.023/s` · `480P 0.10 cr/s`, 4–30s, ref video same price)
- `model-392334768842175204` — Seedance 2.6 Flash Per-Run (`720P 3.00 cr/run` `>=25s` breakeven · `480P 1.90 cr/run` `>=19s` breakeven, no ref video)
- `model-1797839494588339` — Seedance 2.6 Full Saver Per-Run (`720P 5.00 cr/run ≈ $0.032/s @ 30s`, 5–30s, 30 ref imgs + 10 ref vids + 10 ref audios, `>=16s` breakeven vs `model-392314331259042377`)
- `model-392314331259042377` — Seedance 2.6 Flagship Per-Second (`720P 0.33 cr/s`, 10–30s, 30 ref imgs + 10 ref vids + 10 ref audios)
- `model-394873088030400010` — Meta Muse Video 2 (`720P 4–30s Native Synced Audio — flat 1.90 cr / ¥1.90 / ~$0.37`, up to 10 ref imgs, saves 85%–89% vs $2.40 official)
- `model-388373234946412546` — HappyWan Special Per-Second (`10–45s`, `480P 0.12/s · 720P 0.18/s · 1080P 0.30/s`)
- `model-391156574416556714` — HappyWan Per-Run no ref (`5–45s`, `480P 4.025 cr/run · 720P 7.475 cr/run`)
- `model-1797423901545409` — PixVerse V7 Special (`10–60s`, `480P 0.115/s · 720P 0.207/s · 1080P 0.345/s`)
- `model-390902319505469232` — Kling 4.5 (`10–45s`, `480P draft 0.184/s → 1080P 0.6325/s`)
- `model-102055135080874008` — 1080P / 4K Video Upscaler (`1080P 0.028/s · 4K 0.108/s`)
- `model-1796815661017002` — Banana 3 (`香蕉 3`, `1K 0.345 · 2K 0.46 · 4K 0.69`, up to 9 ref imgs)
- `model-1793885493943591` — LJ image2.6 (`1K 0.04 · 2K 0.06 · 4K 0.10`)
