# YWave Seedance 2.5 / Wan 3.0 / MiniMax-H3 Video & Image API Starter Kit (2026)

[![API Docs](https://img.shields.io/badge/API%20Docs-No%20Login%20Required-blue)](https://yw.ljvideo.cn/api-docs?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter)
[![Developer Console](https://img.shields.io/badge/Console-yw.ljvideo.cn%2Fdeveloper-green)](https://yw.ljvideo.cn/developer?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter)
[![Live Pricing](https://img.shields.io/badge/Seedance%202.5-from%20%C2%A50.24%2Fs-orange)](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter)

Production-ready starter kit & integration templates for calling **Seedance 2.5**, **Seedance 2.0**, **Alibaba Wan 3.0**, **MiniMax-H3**, and **9-reference-image keyframe generation** via [**YWave (`yw.ljvideo.cn`)**](https://yw.ljvideo.cn/?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter) — supporting **3 protocols with a single API Key**, **domestic + overseas acceleration domains**, **n8n / Dify / Coze async workflows**, **`Idempotency-Key` retry protection**, **multi-model automatic failover**, and **pay-as-you-go billing from ¥10 (~$1.40 USD)**.

> **中文快速入口**：个人开发者免企业营业执照、免包年、注册无需邀请码（「邀请码（可选）」留空即可），微信/支付宝 **¥10 起充**（¥1 = 1 积分永久不过期），平台确认失败自动退积分。完整免登录 Markdown API 文档：[yw.ljvideo.cn/api-docs](https://yw.ljvideo.cn/api-docs?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter)

---

## Why Developers Choose YWave (`yw.ljvideo.cn`)

1. **Three Compatible Protocols, One API Key**:
   - **Platform Native Open API**: `https://yw.ljvideo.cn/api/open/v1` (`X-API-Key`) — includes `/videos/quote` cost estimation, video upscaling, subtitle removal, and workflow execution.
   - **New API / One-API Compatible**: `https://yw.ljvideo.cn/api/compat/v1` (`Authorization: Bearer`) — drop-in for One-API, New-API, Dify, Coze, n8n, and Sora-format clients.
   - **Volcengine Ark (火山方舟) Compatible**: `https://yw.ljvideo.cn/api/compat/v3` (`Authorization: Bearer`) — swap Base URL & Bearer key to migrate existing ByteDance Seedance SDK code with zero business-logic rewrite.
2. **Global + Domestic Dual Acceleration**:
   - China Direct: `https://yw.ljvideo.cn/api/...`
   - Overseas Accelerated (AWS / Vercel / Cloudflare / US / EU): `https://api.lingjingcz.com/api/...` (same API Key, identical parameters).
3. **Production Engineering Safety**:
   - `Idempotency-Key` header prevents double billing on network timeouts/retries.
   - Platform-confirmed failed generations automatically refund credits (¥0 cost).
   - Login-free API docs with 1-click **"Copy Full Markdown"** for instant ingestion into **Cursor / Claude Code / Codex / Windsurf**.

---

## Verified Live Pricing Snapshot (`1 Credit = ¥1 CNY`)

| Model Route | Billing Mode | Verified Rate | Multimodal & Spec Highlights |
| :--- | :--- | :--- | :--- |
| **Seedance 2.5 Full-Spec Per-Second** | Per second | **480P ¥0.24/s · 720P ¥0.33/s** | Up to 30 ref images + 10 ref videos + 10 ref audios (10s 720P = ¥3.30) |
| **Seedance 2.5 Full-Modal Promo** | Per run | **720P ¥5.60/run** | 30 ref images + 10 ref videos + 10 ref audios |
| **Seedance 2.5 Official Relay (官渠不卡脸)** | Per M tokens (9.5折) | 39.90 (w/ ref video) / 66.50 (no ref) | 16 imgs + 10 vids + 10 audios + **First/Last Frame** + **1080P** |
| **Seedance 2.0 Fast / Mini** | Per run | **720P ¥0.88–¥1.68/run** | 9 ref images; ultra-fast draft/storyboard testing |
| **MiniMax-H3 Promo** | Per run | **768P/720P ¥0.65/run** | 8 ref images + 3 ref videos + 3 ref audios |
| **Alibaba Wan 3.0 Official Relay (万相 3.0)** | Per second (7折) | **480P ¥0.21/s · 720P ¥0.42/s** | 10 imgs + 5 vids + 5 audios + **First/Last Frame** |
| **LJ image2.6 fast (Keyframes)** | Per image | **1K ¥0.05/image** | Up to 9 ref images for character-consistent storyboards |

*Always query `GET /models` or check [yw.ljvideo.cn/models](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter) for real-time catalog availability and rates.*

---

## Quick Start & Included Templates

```bash
export YWAVE_API_KEY="your_api_key_here"
# Domestic China:
export YWAVE_BASE_URL="https://yw.ljvideo.cn/api/open/v1"
# Or Overseas Acceleration:
# export YWAVE_BASE_URL="https://api.lingjingcz.com/api/open/v1"

# 1. Python async polling + Idempotency-Key example
python3 examples/python_ywave_native.py

# 2. Python First/Last Frame keyframe + multi-route failover
python3 examples/python_first_last_frame_and_failover.py

# 3. Node.js Volcengine Ark (/api/compat/v3) drop-in example
node examples/node_volcengine_compat.mjs
```

### Files Included

- [`examples/python_ywave_native.py`](examples/python_ywave_native.py) — Native API (`/api/open/v1`) model catalog discovery, `Idempotency-Key` submission, and 4s polling.
- [`examples/python_first_last_frame_and_failover.py`](examples/python_first_last_frame_and_failover.py) — First-and-Last Frame keyframe payload (`Seedance 2.5 / Wan 3.0`) + automatic route failover when upstream pools fluctuate.
- [`examples/n8n_seedance_async_polling_workflow.json`](examples/n8n_seedance_async_polling_workflow.json) — Ready-to-import n8n workflow with `Wait 15s` + `Loop` + `Idempotency-Key: n8n-{{ $execution.id }}-shot1`.
- [`examples/node_volcengine_compat.mjs`](examples/node_volcengine_compat.mjs) — Drop-in Volcengine Ark `/api/compat/v3` client.
- [`examples/new_api_dify_config.md`](examples/new_api_dify_config.md) — Exact base URLs and headers for One-API, New-API, Dify, Coze, and n8n.

---

## Production Checklist & FAQ

- **Do I need an invite code or business license to register?**  
  No. On [yw.ljvideo.cn/login](https://yw.ljvideo.cn/login?utm_source=github&utm_medium=readme&utm_campaign=ywave_starter), switch to Register and leave `邀请码（可选）` blank. Solo developers can top up from ¥10 via WeChat Pay or Alipay.
- **How long are API-generated videos stored?**  
  Videos saved in the platform bucket remain accessible for **24 hours** after `SUCCESS`. Download and persist outputs to your own R2 / S3 / OSS immediately upon completion.
- **What reference media URLs are accepted?**  
  All `media` URLs must be publicly readable direct `https://` file URLs (with complete query signature parameters if presigned). Do not pass login-gated drive links.

## Deep-Dive Engineering Guides

- [Seedance 2.5 API Complete Developer Guide (CN)](https://gpt.imzyw.com/guides/seedance-2-5-api-complete-developer-guide-2026.html)
- [Volcengine Ark & New API Zero-Rewrite Migration Guide (CN)](https://gpt.imzyw.com/guides/volcengine-ark-new-api-seedance-migration-guide.html)
- [Seedance 2.5 & Wan 3.0 in n8n / Dify / Coze: Async Polling & Failover Guide](https://gpt.imzyw.com/guides/seedance-2-5-wan-3-n8n-dify-coze-workflow-api-guide-2026.html)
- [First-and-Last Frame Video API & 9-Ref Keyframe Consistency Guide](https://gpt.imzyw.com/guides/first-last-frame-video-api-seedance-vs-wan-3-9-ref-keyframe-2026.html)
- [AI Short Drama & E-Commerce Batch Video API Cost Architecture (CN)](https://gpt.imzyw.com/guides/ai-short-drama-batch-video-api-cost-architecture-2026.html)
