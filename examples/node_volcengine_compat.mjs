/**
 * YWave Volcengine Ark (/api/compat/v3) & New API (/api/compat/v1) compatible example (2026-12-21).
 * Uses Authorization: Bearer <YWAVE_API_KEY> and Idempotency-Key.
 *
 * Usage:
 *   node examples/node_volcengine_compat.mjs --dry-run
 *   YWAVE_API_KEY=xxx node examples/node_volcengine_compat.mjs
 *   YWAVE_API_KEY=xxx node examples/node_volcengine_compat.mjs --submit-demo
 */
import crypto from "node:crypto";

const VOLC_BASE = process.env.YWAVE_VOLC_BASE || "https://yw.ljvideo.cn/api/compat/v3";
const NEWAPI_BASE = process.env.YWAVE_NEWAPI_BASE || "https://yw.ljvideo.cn/api/compat/v1";
const VOLC_TASK_PATH = process.env.YWAVE_VOLC_TASK_PATH || "/contents/generations/tasks";
const NEWAPI_VIDEO_PATH = process.env.YWAVE_NEWAPI_VIDEO_PATH || "/videos/generations";
const KEY = process.env.YWAVE_API_KEY?.trim();

// Verified live public model IDs (2026-12-26):
// Note: For Global English White-Label REST API, call https://studio.imzyw.com/api/open/v1
export const MODELS = {
  seedance26FlashPerSec: "model-392400771926196214", // 720P 0.12 cr/s (~$0.023/s) & 480P 0.10 cr/s (4–30s, ref video same)
  seedance26FlashPerRun: "model-392334768842175204", // 720P 3.00 cr/run (>=25s) & 480P 1.90 cr/run (>=19s, no ref)
  seedance26SuperRun: "model-1797839494588339",      // 720P 5.00 cr/run (~$0.032/s @ 30s, 30 ref imgs + 10 ref vids + 10 ref audios)
  metaMuseVideo2Flat: "model-394873088030400010",    // 720P 4–30s Native Synced Audio — flat 1.90 cr (¥1.90 / ~$0.37)
  happyWanSpecialPerSec: "model-388373234946412546", // 10–45s: 480P 0.12 / 720P 0.18 / 1080P 0.30 cr/s
  happyWanPerRun: "model-391156574416556714",        // 5–45s no ref: 480P 4.025 / 720P 7.475 cr/run
  pixverseV7Special: "model-1797423901545409",       // 10–60s: 480P 0.115 / 720P 0.207 / 1080P 0.345 (~62% off)
  kling45: "model-390902319505469232",               // 10–45s: 480P draft 0.184 -> 1080P 0.6325 cr/s
  banana3: "model-1796815661017002",                 // 香蕉 3: 1K 0.345 / 2K 0.46 / 4K 0.69 (up to 9 ref imgs)
  midjourneyV9: "model-1798050716057105",            // 1K 4-grid 0.575 cr/run (~$0.11 / 4 imgs)
  ljImage26: "model-1793885493943591",               // 1K 0.04 / 2K 0.06 / 4K 0.10 cr
};

export function buildSeedance26VolcPayload(prompt) {
  // Confirm optional fields & task path in https://yw.ljvideo.cn/api-docs
  return {
    model: MODELS.seedance26FlashPerSec,
    content: [{ type: "text", text: prompt }],
  };
}

export function buildHappyWanNewApiPayload(prompt, duration = 20, resolution = "720p") {
  // Confirm optional fields & task path in https://yw.ljvideo.cn/api-docs
  return {
    model: MODELS.happyWanSpecialPerSec,
    prompt,
    duration,
    resolution,
  };
}

async function listModels(base) {
  const res = await fetch(`${base}/models`, {
    headers: { Authorization: `Bearer ${KEY}` },
    signal: AbortSignal.timeout(15000),
  });
  if (!res.ok) throw new Error(`GET ${base}/models HTTP ${res.status}: ${await res.text()}`);
  return res.json();
}

async function submitTask(base, path, payload, idempotencyKey) {
  const res = await fetch(`${base}${path}`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${KEY}`,
      "Idempotency-Key": idempotencyKey,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
    signal: AbortSignal.timeout(30000),
  });
  if (!res.ok) throw new Error(`POST ${base}${path} HTTP ${res.status}: ${await res.text()}`);
  return res.json();
}

async function main() {
  const args = new Set(process.argv.slice(2));
  const sd26Payload = buildSeedance26VolcPayload(
    "Slow dolly-in shot of a ceramic coffee mug on a sunlit wooden counter, natural morning steam, 720p"
  );
  const happyWanPayload = buildHappyWanNewApiPayload(
    "Continuous 20-second drone orbit around a futuristic coastal observatory at sunset, 720p",
    20,
    "720p"
  );

  if (args.has("--dry-run")) {
    console.log("DRY RUN — Volcengine Ark compat:", `${VOLC_BASE}${VOLC_TASK_PATH}`);
    console.log(JSON.stringify(sd26Payload, null, 2));
    console.log("DRY RUN — New API compat:", `${NEWAPI_BASE}${NEWAPI_VIDEO_PATH}`);
    console.log(JSON.stringify(happyWanPayload, null, 2));
    return;
  }

  if (!KEY) {
    console.error("Set YWAVE_API_KEY first (create at https://yw.ljvideo.cn/developer), or pass --dry-run");
    process.exit(1);
  }

  const data = await listModels(VOLC_BASE);
  console.log("Compatible model IDs:", (data.data || []).slice(0, 12).map((m) => m.id));

  if (args.has("--submit-demo")) {
    const runKey = `sd26-node-${crypto.randomUUID()}`;
    const result = await submitTask(VOLC_BASE, VOLC_TASK_PATH, sd26Payload, runKey);
    console.log("Submitted Seedance 2.6 Flash task:", JSON.stringify(result, null, 2));
  }
}

main().catch((err) => {
  console.error(err.message);
  process.exitCode = 1;
});
