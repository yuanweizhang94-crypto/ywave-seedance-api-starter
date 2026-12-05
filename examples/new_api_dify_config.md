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
