/**
 * YWave Volcengine Ark (/api/compat/v3) & New API (/api/compat/v1) compatible example.
 * Uses Authorization: Bearer <YWAVE_API_KEY> and Idempotency-Key.
 */
const BASE = process.env.YWAVE_VOLC_BASE || "https://yw.ljvideo.cn/api/compat/v3";
const KEY = process.env.YWAVE_API_KEY;

if (!KEY) {
  console.error("Set YWAVE_API_KEY first (create at https://yw.ljvideo.cn/developer)");
  process.exit(1);
}

const res = await fetch(`${BASE}/models`, {
  headers: { Authorization: `Bearer ${KEY}` },
});
if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
const data = await res.json();
console.log("Compatible model IDs:", (data.data || []).slice(0, 10).map((m) => m.id));
