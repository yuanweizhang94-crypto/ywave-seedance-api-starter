# YWave Seedance 2.6 / HappyWan (45s) / PixVerse V7 (60s) / Kling 4.5 / Magic MJ API Starter Kit (2026)

[![API Docs](https://img.shields.io/badge/API%20Docs-No%20Login%20Required-blue)](https://yw.ljvideo.cn/api-docs?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26)
[![Model Catalog](https://img.shields.io/badge/Models-Live%20Catalog-indigo)](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26)
[![Seedance 2.6 Flash](https://img.shields.io/badge/Seedance%202.6%20Flash-%C2%A50.115%2Fs-orange)](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26)
[![Cost Calculator](https://img.shields.io/badge/Cost%20Calculator-Live%20Demo-green)](https://yuanweizhang94-crypto.github.io/seedance-2-5-cost-calculator/?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26)

> **New — No-Login Browser Studio & Global API (40+ Models):** Try **Seedance 2.6, Kling 4.5, Meta Muse Video 2, PixVerse V7 (60s), HappyWan (45s) & 4K Upscaler** directly in your browser (pure English, no China phone, credits never expire, auto-refund on failures) → **[Open YWave Studio](https://studio.imzyw.com/?utm_source=github&utm_medium=readme&utm_campaign=seedance_starter)** · API Base: `https://studio.imzyw.com/api/open/v1` · **[Get Prepaid Key (USDT / PayPal)](https://ai.gptyw.pro/video-api.html?utm_source=github&utm_medium=readme&utm_campaign=seedance_starter)** · **[Z2U Storefront (Card / Global Wallets)](https://www.z2u.com/shop/ywshop)**

Production-ready starter kit & templates for calling **Seedance 2.6 (all 5 modes)**, **HappyWan / Wan 4.0 (up to 45s)**, **PixVerse V7 (up to 60s)**, **Kling 4.5 (up to 45s)**, **Seedance 2.5**, **MiniMax-H3**, **Banana 3 (`香蕉 3`)**, **Magic MJ**, and **LJ image2.6** via [**YWave (`yw.ljvideo.cn`)**](https://yw.ljvideo.cn/?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26) — supporting **3 protocols with a single API Key**, **domestic + global acceleration**, **`Idempotency-Key` retry protection**, **multi-route failover**, and **pay-as-you-go billing from ¥10 (~$1.40 USD)**.

> **中文快速入口**：个人开发者**免企业营业执照、免包年、免邀请码**（「邀请码（可选）」留空即可），微信/支付宝 **¥10 起充**（¥1 = 1 积分永久不过期），平台确认失败自动退积分，**5% 终身推荐返积分**已开启。完整免登录 Markdown API 文档：[yw.ljvideo.cn/api-docs](https://yw.ljvideo.cn/api-docs?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26) · 实时模型广场：[yw.ljvideo.cn/models](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26) · 在线成本计算器：[Seedance 2.6 / HappyWan 成本计算器](https://yuanweizhang94-crypto.github.io/seedance-2-5-cost-calculator/)

---

## Endpoints & Protocols (1 API Key Works Everywhere)

| Protocol / Client | China Direct | Global Acceleration | Auth Header |
| :--- | :--- | :--- | :--- |
| **Native Open API** (quote, workflow, polling) | `https://yw.ljvideo.cn/api/open/v1` | `https://api.lingjingcz.com/api/open/v1` | `X-API-Key: <KEY>` |
| **New API / One-API** (Dify / Coze / Sora-compat) | `https://yw.ljvideo.cn/api/compat/v1` | `https://api.lingjingcz.com/api/compat/v1` | `Authorization: Bearer <KEY>` |
| **Volcengine Ark Drop-in** (ByteDance SDK) | `https://yw.ljvideo.cn/api/compat/v3` | `https://api.lingjingcz.com/api/compat/v3` | `Authorization: Bearer <KEY>` |

- **Login-Free Markdown API Docs**: [`https://yw.ljvideo.cn/api-docs`](https://yw.ljvideo.cn/api-docs?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26) — one-click **Copy Full Markdown** for Cursor, Claude Code, Codex, and Windsurf.
- **Key Perks**: No business license required · No invite code required · ¥10 min top-up (WeChat/Alipay) · Credits never expire · Confirmed failures auto-refunded (¥0 cost) · **5% lifetime referral credit program** active.

---

## Verified Public Retail Pricing (2026-12-23, `1 Credit = ¥1 CNY`)

### 1. Seedance 2.6 (5 Live Models, 720P, 4–30s) & Seedance 2.5

| Model Name | Live Model ID | Billing Mode | Official Ref Rate | YWave Retail Price | Saving / Routing Tip |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Seedance 2.6 Flash Per-Second** | `model-392400771926196214` | Per second (4–30s, ref same price) | ~¥1.51/s (Volcengine) | **¥0.115/s** (same w/ ref video) | **>80% off (~92.4% off)** ¥1.51/s (30s = ¥3.45) |
| **Seedance 2.6 Flash Per-Run** | `model-392334768842175204` | Per run (4–30s, no ref video) | ~¥45.30 (30s) | **¥2.875/run** | Cheaper than Flash per-second at **>=25s** (25–30s) |
| **Seedance 2.6 Flagship Per-Second** | `model-392314331259042377` | Per second (10–30s) | ~¥1.51–1.814/s | **¥0.3335/s** | *`MAINTENANCE` on 2026-12-23 check — verify via `GET /models` or route to Super Deal* |
| **Seedance 2.6 Super Deal Per-Run** | `model-1797839494588339` | Per run (5–30s, **30 ref imgs + 10 ref vids + 10 ref audios**) | ~¥45.30–63.49 | **¥5.175/run** | Cheaper than Flagship per-second at **>=16s** (16–30s) |
| **Seedance 2.6 Flagship Per-Run** (no ref video) | `model-392326527665961837` | Per run (4–30s) | ~¥45.30 (30s) | **¥8.625/run** | Cheaper than Flagship per-second at **26–30s** |
| **Seedance 2.5** | `model-380066518676792496` | Per second (4–30s) | ~¥1.814/billed s (720P) | **480P ¥0.2379/s · 720P ¥0.3289/s** | *Verify live status via `GET /models` (`MAINTENANCE` on 2026-12-23)* |

### 2. HappyWan (Wan 4.0, up to 45s Single Shot) vs Official Alibaba Cloud Bailian

Official Alibaba Cloud Bailian reference rates: **480P ¥0.30/s · 720P ¥0.60/s · 1080P ¥1.20/s** (a 45s 720P clip costs **¥27.00** officially).

| Model Name | Live Model ID | Duration | 480P | 720P | 1080P | Saving vs Bailian |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **HappyWan Special Per-Second** | `model-388373234946412546` | 10–45s | **¥0.092/s** | **¥0.161/s** | **¥0.2875/s** | **Save 69%–76%** |
| **HappyWan High-Quota Per-Second** | `model-179675078077178843` | 5–45s | **¥0.138/s** | **¥0.299/s** | **¥0.552/s** | **Save 50.2%–54.0%** |
| **HappyWan Per-Run** (no ref video) | `model-391156574416556714` | 5–45s | **¥3.45/run** | **¥5.175/run** | — | **Save 81%** on 45s 720P (`>=33s` breakeven) |

### 3. Ultra-Long Video (up to 60s), MiniMax-H3 & Image Generation

| Model Name | Live Model ID | Spec / Duration | YWave Retail Price |
| :--- | :--- | :--- | :--- |
| **PixVerse V7 Special** | `model-1797423901545409` | 10–60s ultra-long shot | **480P ¥0.115/s · 720P ¥0.207/s · 1080P ¥0.345/s** (**~62% below ~¥0.90/s official 1080P**) |
| **Kling 4.5** | `model-390902319505469232` | 10–45s (first/last frame) | **480P draft ¥0.184/s · 1080P ¥0.6325/s** (480P draft → 1080P final workflow) |
| **MiniMax-H3 Special** | `model-1793543789907796` | 768P, 15s (draft/storyboard) | **¥0.65/run** |
| **Banana 3 (`香蕉 3`)** | `model-1796815661017002` | Single image (up to 9 ref imgs) | **1K ¥0.345 · 2K ¥0.46 · 4K ¥0.69** |
| **Magic MJ** *(verify live status)* | `model-389365808612900864` | 4-image grid | **1K ¥0.575/run · 2K ¥0.92/run** |
| **LJ image2.6** | `model-1793885493943591` | Single image / keyframe | **1K ¥0.05 · 2K ¥0.075 · 4K ¥0.125** |

*Always verify real-time availability and exact route parameters via `GET /models` or [yw.ljvideo.cn/models](https://yw.ljvideo.cn/models?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26).*

### Smart Route Selection Cheatsheet (最省钱路由速查)

- **Seedance 2.6 Flash (720P)**: 4–24s → `model-392400771926196214` (¥0.115/s); **25–30s** → `model-392334768842175204` (¥2.875/run).
- **Seedance 2.6 Flagship (720P)**: **Super Deal** `model-1797839494588339` (¥5.175/run, 5–30s, **30 ref images + 10 ref videos + 10 ref audios**, `>=16s` breakeven vs ¥0.3335/s `model-392314331259042377`) or `model-392326527665961837` (¥8.625/run no ref video).
- **HappyWan 45s**: 480P **38–45s** / 720P **33–45s** (no ref video) → `model-391156574416556714` (¥3.45 / ¥5.175 per run); shorter or 1080P → `model-388373234946412546` (Special per-second).
- **Kling 4.5 Draft-to-Final (10–45s)**: Validate motion & first/last frames in **480P draft mode** (`model-390902319505469232`, ¥0.184/s), then render final cut in **1080P** (¥0.6325/s).
- **PixVerse V7 60s 1080P**: `model-1797423901545409` (¥0.345/s, ~62% below ~¥0.90/s official 1080P).
- **Draft-to-Final Pipeline**: Use `MiniMax-H3` (`¥0.65/run`) or `Seedance 2.6 Flash` (`¥0.115/s`) for motion drafts, and `LJ image2.6` (`¥0.05/img`), `Banana 3` (`model-1796815661017002`, 1K ¥0.345 / 2K ¥0.46 / 4K ¥0.69), or `Magic MJ` (`¥0.575/4-grid`) for keyframes before rendering your final take.

---

## Quick Start (cURL · Python · Node.js)

```bash
export YWAVE_API_KEY="your_api_key_here"

# List models via Volcengine Ark compatible endpoint (/api/compat/v3)
curl -sS "https://yw.ljvideo.cn/api/compat/v3/models" \
  -H "Authorization: Bearer ${YWAVE_API_KEY}"

# Submit Seedance 2.6 Flash (model-392400771926196214) via Volcengine Ark compat (/api/compat/v3)
# (Verify exact task path & optional fields in https://yw.ljvideo.cn/api-docs)
curl -sS -X POST "https://yw.ljvideo.cn/api/compat/v3/contents/generations/tasks" \
  -H "Authorization: Bearer ${YWAVE_API_KEY}" \
  -H "Idempotency-Key: sd26-demo-001" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "model-392400771926196214",
    "content": [
      {"type": "text", "text": "Cinematic slow dolly-in of a sunlit ceramic coffee mug with morning steam, 720p"}
    ]
  }'

# Submit HappyWan Special (model-388373234946412546) via New API compat (/api/compat/v1)
curl -sS -X POST "https://yw.ljvideo.cn/api/compat/v1/videos/generations" \
  -H "Authorization: Bearer ${YWAVE_API_KEY}" \
  -H "Idempotency-Key: happywan-demo-001" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "model-388373234946412546",
    "prompt": "Continuous 20-second drone orbit around a futuristic coastal observatory at sunset, 720p",
    "duration": 20,
    "resolution": "720p"
  }'
```

### Run Included Examples (Safe Dry-Run Supported)

```bash
# 1. Zero-dependency Python demo for Seedance 2.6 Flash (/api/compat/v3) & HappyWan (/api/compat/v1)
python3 examples/python_compat_seedance26_happywan.py --dry-run

# 2. Node.js Volcengine Ark (/api/compat/v3) & New API (/api/compat/v1) client
node examples/node_volcengine_compat.mjs --dry-run

# 3. Shell cURL walkthrough (prints commands unless YWAVE_EXECUTE=1)
bash examples/curl_seedance26_and_happywan.sh

# 4. Native Open API (/api/open/v1) catalog + LJ image2.6 + Seedance 2.6 Flash + polling
python3 examples/python_ywave_native.py

# 5. First/Last Frame keyframe continuity + multi-model automatic failover
python3 examples/python_first_last_frame_and_failover.py
```

### Files Included

- [`examples/python_compat_seedance26_happywan.py`](examples/python_compat_seedance26_happywan.py) — Zero-dependency Python client for Seedance 2.6 Flash (`/api/compat/v3`) and HappyWan (`/api/compat/v1`) with `--dry-run` safety.
- [`examples/node_volcengine_compat.mjs`](examples/node_volcengine_compat.mjs) — Node.js 20+ client covering Volcengine Ark (`/api/compat/v3`) & New API (`/api/compat/v1`) using exact live `model-*` IDs.
- [`examples/curl_seedance26_and_happywan.sh`](examples/curl_seedance26_and_happywan.sh) — Safe shell template with cURL requests for Seedance 2.6 Flash and HappyWan.
- [`examples/python_ywave_native.py`](examples/python_ywave_native.py) — Native API (`/api/open/v1`) model discovery, `LJ image2.6` keyframe (`model-1793885493943591`), `Seedance 2.6 Flash` (`model-392400771926196214`), `Idempotency-Key`, and polling.
- [`examples/python_first_last_frame_and_failover.py`](examples/python_first_last_frame_and_failover.py) — First/Last Frame payload + automatic route failover (`Seedance 2.6` / `HappyWan` / `Seedance 2.5`).
- [`examples/n8n_seedance_async_polling_workflow.json`](examples/n8n_seedance_async_polling_workflow.json) — Ready-to-import n8n async polling workflow.
- [`examples/new_api_dify_config.md`](examples/new_api_dify_config.md) — Base URLs and headers for One-API, New-API, Dify, Coze, and n8n.

---

## 中文开发者指南

### 为什么用 YWave 接入 Seedance 2.6 与 HappyWan？
- **一套 Key 通吃三大协议**：原生 Open API（`/api/open/v1`，`X-API-Key`）、New API / One-API 兼容（`/api/compat/v1`，`Bearer`）、火山方舟兼容（`/api/compat/v3`，`Bearer`）。
- **国内直连 + 海外加速**：国内用 `https://yw.ljvideo.cn`，海外服务器 / Vercel / Cloudflare / n8n Cloud 替换为 `https://api.lingjingcz.com`，参数与密钥完全一致。
- **低门槛高确定性**：个人开发者免营业执照、免包年、注册无需邀请码（「邀请码（可选）」留空即可），微信/支付宝 **¥10 起充**（¥1 = 1 积分永久不过期），确认失败自动退积分，支持 `Idempotency-Key` 幂等防重复扣费。
- **5% 终身推荐返积分**：邀请好友充值持续享 5% 终身积分奖励。
- **24 小时对象存储**：任务返回 `SUCCESS` 后，平台生成的视频/图片在桶内保留 **24 小时**，请及时转存至自有 OSS / R2 / S3。
- **参考素材链接要求**：所有 `media` URL 必须为公网直链 `https://` 文件地址（如含预签名参数请保留完整 query），请勿传入需登录的网盘分享页。

### 常用模型一键选型
- **极致低价批量出片**：Seedance 2.6 Flash（24 秒内选按秒 `model-392400771926196214` **¥0.115/s**；25–30 秒选按条 `model-392334768842175204` **¥2.875/条**）。
- **高质量成片 / 含参考视频**：Seedance 2.6 Flagship（15 秒内选按秒 `model-392314331259042377` **¥0.3335/s**；16–30 秒优先选特惠按条 `model-1797839494588339` **¥5.175/条**）。
- **一镜到底 45 秒长镜头**：HappyWan（万相 4.0）对比阿里云百炼官方（480P ¥0.30/s、720P ¥0.60/s、1080P ¥1.20/s），特惠按秒最高省 **76%**；45 秒 720P 无参考视频按条仅 **¥5.175/条**（比官方 ¥27.00 省 **80.8%**）。
- **60 秒超长镜头 / 多图分镜**：PixVerse V7（10–60s，1080P ¥0.345/s 较官方约 ¥0.90/s 省 ~62%）、Kling 4.5（10–45s，推荐 480P 草稿 ¥0.184/s → 1080P 成片 ¥0.6325/s）、Banana 3 香蕉 3（`model-1796815661017002`，1K ¥0.345 / 2K ¥0.46 / 4K ¥0.69）、Magic MJ 四宫格（1K ¥0.575/次、2K ¥0.92/次）、LJ image2.6（1K ¥0.05/张）。

---

## FAQ

- **Do I need an invite code or business license to register?**  
  No. On [yw.ljvideo.cn/login](https://yw.ljvideo.cn/login?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26), switch to Register and leave `邀请码（可选）` blank. Solo developers can top up from ¥10 via WeChat Pay or Alipay.
- **How long are API-generated outputs stored?**  
  Platform storage retains outputs for **24 hours** after `SUCCESS`. Download and persist to your own R2 / S3 / OSS immediately.
- **What reference media URLs are accepted?**  
  Publicly readable direct `https://` URLs (keep full signed query parameters). Do not pass login-gated drive links.

## Deep-Dive Guides & Tools

- [Interactive 2026 Cost Calculator (Seedance 2.6 + HappyWan + PixVerse V7 + Kling 4.5)](https://yuanweizhang94-crypto.github.io/seedance-2-5-cost-calculator/?utm_source=github&utm_medium=repo&utm_campaign=ywave_sd26)
- [Seedance 2.5 API Complete Developer Guide (CN)](https://gpt.imzyw.com/guides/seedance-2-5-api-complete-developer-guide-2026.html)
- [Volcengine Ark & New API Zero-Rewrite Migration Guide (CN)](https://gpt.imzyw.com/guides/volcengine-ark-new-api-seedance-migration-guide.html)
- [Seedance 2.5 & Wan 3.0 in n8n / Dify / Coze: Async Polling & Failover Guide](https://gpt.imzyw.com/guides/seedance-2-5-wan-3-n8n-dify-coze-workflow-api-guide-2026.html)
- [First-and-Last Frame Video API & 9-Ref Keyframe Consistency Guide](https://gpt.imzyw.com/guides/first-last-frame-video-api-seedance-vs-wan-3-9-ref-keyframe-2026.html)
- [AI Short Drama & E-Commerce Batch Video API Cost Architecture (CN)](https://gpt.imzyw.com/guides/ai-short-drama-batch-video-api-cost-architecture-2026.html)
