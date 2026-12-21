"""YWave First-and-Last Frame Keyframe Continuity + Multi-Model Failover Example (2026).

Demonstrates:
1. Checking live enabled models via GET /models before routing.
2. Submitting a First/Last Frame keyframe video job via Volcengine-compatible (/api/compat/v3)
   or Native (/api/open/v1) endpoints with deterministic Idempotency-Key.
3. Automatic fallback from promo pool to official relay routes when an upstream route is
   under temporary maintenance or rate-limited (platform auto-refunds confirmed failures).
"""
import os
import time
import uuid
import requests

NATIVE_BASE = os.getenv("YWAVE_BASE_URL", "https://yw.ljvideo.cn/api/open/v1")
VOLC_BASE = os.getenv("YWAVE_VOLC_BASE", "https://yw.ljvideo.cn/api/compat/v3")
API_KEY = os.environ["YWAVE_API_KEY"]


def discover_active_models() -> list[dict]:
    r = requests.get(f"{NATIVE_BASE}/models", headers={"X-API-Key": API_KEY}, timeout=15)
    r.raise_for_status()
    return r.json().get("data", [])


def submit_with_failover(
    candidate_models: list[str],
    prompt: str,
    first_frame_url: str,
    last_frame_url: str,
    job_slug: str,
) -> tuple[str, str]:
    """Try ordered model routes with deterministic Idempotency-Key per route."""
    last_error = None
    for idx, model_code in enumerate(candidate_models):
        idem_key = f"{job_slug}-route{idx}"
        payload = {
            "model": model_code,
            "prompt": prompt,
            "duration": 5,
            "resolution": "720p",
            "media": [
                {"type": "image", "role": "first_frame", "url": first_frame_url},
                {"type": "image", "role": "last_frame", "url": last_frame_url},
            ],
        }
        try:
            r = requests.post(
                f"{NATIVE_BASE}/videos/generations",
                headers={
                    "X-API-Key": API_KEY,
                    "Idempotency-Key": idem_key,
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=30,
            )
            if r.status_code in (429, 502, 503, 504):
                last_error = f"HTTP {r.status_code} on {model_code}: {r.text[:200]}"
                continue
            r.raise_for_status()
            run_id = r.json()["data"]["id"]
            return model_code, run_id
        except requests.RequestException as exc:
            last_error = f"{model_code} exception: {exc}"
            continue
    raise RuntimeError(f"All candidate routes failed: {last_error}")


def poll_and_persist(run_id: str, timeout_sec: int = 300) -> list[str]:
    """Poll until SUCCESS; caller must mirror outputs to OSS/R2/S3 within 24 hours."""
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        r = requests.get(f"{NATIVE_BASE}/runs/{run_id}", headers={"X-API-Key": API_KEY}, timeout=15)
        r.raise_for_status()
        data = r.json().get("data", {})
        status = data.get("status")
        if status == "SUCCESS":
            return data.get("outputs", [])
        if status in ("FAILED", "ERROR", "CANCELED"):
            raise RuntimeError(f"Run {run_id} ended with {status} (credits auto-refunded): {data}")
        time.sleep(5)
    raise TimeoutError(f"Run {run_id} polling exceeded {timeout_sec}s")


if __name__ == "__main__":
    active = discover_active_models()
    print(f"Discovered {len(active)} live models at {NATIVE_BASE}/models")
    # Inspect the returned model codes before setting priority routes
    # (e.g. Seedance 2.6 Flash model-392400771926196214 -> HappyWan model-388373234946412546 -> Seedance 2.5 model-380066518676792496):
    print("Sample IDs:", [m.get("id") or m.get("code") for m in active[:8]])
    job = f"flf-{uuid.uuid4().hex[:8]}"
    print(f"Template ready for job {job} (set public HTTPS keyframe URLs before submitting).")
