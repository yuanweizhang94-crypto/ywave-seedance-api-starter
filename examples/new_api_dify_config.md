# YWave in One-API / New-API / Dify / Coze / n8n

YWave exposes an OpenAI / New-API compatible channel alongside its Native Open API and Volcengine Ark compatible API.

## 1. Endpoints & Headers

| Client | Base URL (China) | Base URL (Overseas) | Auth Header |
| :--- | :--- | :--- | :--- |
| **Dify / Coze / n8n (HTTP Node)** | `https://yw.ljvideo.cn/api/open/v1` | `https://api.lingjingcz.com/api/open/v1` | `X-API-Key: <YWAVE_API_KEY>` |
| **One-API / New-API Channel** | `https://yw.ljvideo.cn/api/compat/v1` | `https://api.lingjingcz.com/api/compat/v1` | `Authorization: Bearer <YWAVE_API_KEY>` |
| **Volcengine Ark Seedance SDK** | `https://yw.ljvideo.cn/api/compat/v3` | `https://api.lingjingcz.com/api/compat/v3` | `Authorization: Bearer <YWAVE_API_KEY>` |

## 2. Dify / Coze HTTP Request Node Setup

1. **Discover live models**: Call `GET {BASE_URL}/models` with your key first to get current `id` (`model-<digits>`), and verify model status before batch jobs.
2. **Submit with idempotency**: Set `Idempotency-Key: dify-{{workflow_run_id}}-shot1` (or `n8n-{{ $execution.id }}-shot1`) so transient HTTP timeouts never cause double charges.
3. **Async Polling Loop**: HTTP 200 only means the task was queued (`data.id`). Poll `GET {BASE_URL}/runs/{id}` every 10–15 seconds in n8n (or 4–5 seconds in Python/Node workers) until `data.status == "SUCCESS"`.
4. **24-Hour Persistence**: Generated outputs are stored for 24 hours after `SUCCESS`. Download and persist to your own R2 / S3 / OSS immediately.
5. **No Duplicate `/v1`**: If your One-API/New-API client appends `/v1` automatically, set the channel base without a trailing `/v1`.

## 3. Popular Verified Model IDs (2026-12-23)

- `model-392400771926196214` — Seedance 2.6 Flash Per-Second (`720P ¥0.115/s`, 4–30s, ref video same price)
- `model-392334768842175204` — Seedance 2.6 Flash Per-Run (`720P ¥2.875/run`, `>=25s` breakeven, no ref video)
- `model-1797839494588339` — Seedance 2.6 Super Deal Per-Run (`720P ¥5.175/run`, 5–30s, 30 ref imgs + 10 ref vids + 10 ref audios, `>=16s` breakeven vs `model-392314331259042377`)
- `model-388373234946412546` — HappyWan Special Per-Second (`10–45s`, `480P ¥0.092/s · 720P ¥0.161/s · 1080P ¥0.2875/s`)
- `model-391156574416556714` — HappyWan Per-Run no ref (`5–45s`, `480P ¥3.45/run · 720P ¥5.175/run`, `>=33s` breakeven @ 720P)
- `model-1797423901545409` — PixVerse V7 Special (`10–60s`, `480P ¥0.115/s · 720P ¥0.207/s · 1080P ¥0.345/s`, ~62% below ~¥0.90/s official 1080P)
- `model-390902319505469232` — Kling 4.5 (`10–45s`, `480P draft ¥0.184/s → 1080P ¥0.6325/s`)
- `model-1793543789907796` — MiniMax-H3 Special (`768P 15s ¥0.65/run`)
- `model-1796815661017002` — Banana 3 (`香蕉 3`, `1K ¥0.345 · 2K ¥0.46 · 4K ¥0.69`, up to 9 ref imgs)
- `model-389365808612900864` — Magic MJ (`1K 4-grid ¥0.575/run · 2K 4-grid ¥0.92/run`, verify live status)
- `model-1793885493943591` — LJ image2.6 (`1K ¥0.05 · 2K ¥0.075 · 4K ¥0.125`)
- `model-380066518676792496` — Seedance 2.5 (`480P ¥0.2379/s · 720P ¥0.3289/s`, verify live status)
