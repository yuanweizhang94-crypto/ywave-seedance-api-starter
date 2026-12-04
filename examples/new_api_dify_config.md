# One-API / New-API / Dify / n8n Channel Setup for YWave

- **Channel Type**: OpenAI / New API Compatible
- **Base URL (China)**: `https://yw.ljvideo.cn/api/compat/v1`
- **Base URL (Overseas)**: `https://api.lingjingcz.com/api/compat/v1`
- **Auth Header**: `Authorization: Bearer <YOUR_YWAVE_API_KEY>`
- **Model Discovery**: `GET /models` → pick returned `data[].id` (format `model-<digits>`)
- **Important**: Do not duplicate `/v1` if your client appends `/v1` automatically.
