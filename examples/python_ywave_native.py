"""YWave Native Open API example: Seedance 2.6 Flash, HappyWan, LJ image2.6, Idempotency-Key & polling."""
from __future__ import annotations

import os
import sys
import time
import uuid
import requests

# Defaults to Global English White-Label Gateway; set YWAVE_BASE_URL=https://yw.ljvideo.cn/api/open/v1 in mainland China.
BASE_URL = os.getenv("YWAVE_BASE_URL", "https://studio.imzyw.com/api/open/v1")

# Verified live public model IDs (2026-12-26):
SEEDANCE_26_FLASH_SEC = "model-392400771926196214"     # 720P 0.12 cr/s (~$0.023/s) & 480P 0.10 cr/s (4–30s, ref video same)
SEEDANCE_26_FLASH_RUN = "model-392334768842175204"     # 720P 3.00 cr/run (>=25s breakeven) & 480P 1.90 cr/run (>=19s, no ref)
SEEDANCE_26_SUPER_RUN = "model-1797839494588339"       # 720P 5.00 cr/run (~$0.032/s @ 30s, 30 ref imgs + 10 ref vids + 10 ref audios)
META_MUSE_VIDEO_2 = "model-394873088030400010"         # 720P 4–30s Native Synced Audio — flat 1.90 cr (¥1.90 / ~$0.37)
HAPPYWAN_SPECIAL_SEC = "model-388373234946412546"      # 10–45s: 480P 0.12/s, 720P 0.18/s, 1080P 0.30/s
PIXVERSE_V7_SPECIAL = "model-1797423901545409"         # 10–60s: 480P 0.115/s, 720P 0.207/s, 1080P 0.345/s (~62% off)
KLING_45 = "model-390902319505469232"                  # 10–45s: 480P draft 0.184/s -> 1080P 0.6325/s
BANANA_3 = "model-1796815661017002"                    # 香蕉 3: 1K 0.345, 2K 0.46, 4K 0.69 (up to 9 ref imgs)
LJ_IMAGE_26 = "model-1793885493943591"                 # 1K 0.04, 2K 0.06, 4K 0.10


def _api_key() -> str:
    key = os.getenv("YWAVE_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Set YWAVE_API_KEY first (create at https://yw.ljvideo.cn/developer)")
    return key


def list_models():
    r = requests.get(f"{BASE_URL}/models", headers={"X-API-Key": _api_key()}, timeout=15)
    r.raise_for_status()
    return r.json()


def submit_image_keyframe(prompt: str, model_code: str = LJ_IMAGE_26):
    """LJ image2.6 1K keyframe (¥0.05/image) with deterministic Idempotency-Key retry protection."""
    idem_key = f"kf-{uuid.uuid4()}"
    r = requests.post(
        f"{BASE_URL}/images/generations",
        headers={
            "X-API-Key": _api_key(),
            "Idempotency-Key": idem_key,
            "Content-Type": "application/json",
        },
        json={
            "model": model_code,
            "variant": "DEFAULT",
            "resolution": "IMAGE_1K",
            "prompt": prompt,
            "aspect_ratio": "16:9",
            "media": [],
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["id"]


def submit_video_generation(
    prompt: str,
    model_code: str = SEEDANCE_26_FLASH_SEC,
    duration: int = 10,
    resolution: str = "720p",
    aspect_ratio: str = "16:9",
    media: list | None = None,
    idempotency_key: str | None = None,
):
    """Submit an async video generation job via Native Open API (/api/open/v1).

    Defaults to Seedance 2.6 Flash Per-Second (model-392400771926196214, ¥0.115/s).
    For 25–30s Flash clips, switch to SEEDANCE_26_FLASH_RUN (¥2.875/run).
    For 10–45s single shots, switch to HAPPYWAN_SPECIAL_SEC (model-388373234946412546).
    """
    idem_key = idempotency_key or f"vid-{uuid.uuid4()}"
    r = requests.post(
        f"{BASE_URL}/videos/generations",
        headers={
            "X-API-Key": _api_key(),
            "Idempotency-Key": idem_key,
            "Content-Type": "application/json",
        },
        json={
            "model": model_code,
            "prompt": prompt,
            "duration": duration,
            "resolution": resolution,
            "aspect_ratio": aspect_ratio,
            "media": media or [],
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["id"]


def poll_until_done(run_id: str, interval_sec: int = 4, max_wait_sec: int = 300):
    deadline = time.time() + max_wait_sec
    while time.time() < deadline:
        r = requests.get(
            f"{BASE_URL}/runs/{run_id}",
            headers={"X-API-Key": _api_key()},
            timeout=15,
        )
        r.raise_for_status()
        payload = r.json()
        status = payload.get("data", {}).get("status")
        if status == "SUCCESS":
            # Persist outputs to your own OSS/R2/S3 within 24 hours!
            return payload["data"].get("outputs", [])
        if status in ("FAILED", "ERROR", "CANCELED"):
            raise RuntimeError(f"Task failed (credits auto-refunded): {payload}")
        time.sleep(interval_sec)
    raise TimeoutError(f"Run {run_id} did not finish within {max_wait_sec}s")


if __name__ == "__main__":
    if "--dry-run" in sys.argv:
        print("DRY RUN — Native Open API Base:", BASE_URL)
        print("Seedance 2.6 Flash (per-s):", SEEDANCE_26_FLASH_SEC)
        print("Seedance 2.6 Flash (per-run):", SEEDANCE_26_FLASH_RUN)
        print("Seedance 2.6 Full Saver (per-run):", SEEDANCE_26_SUPER_RUN)
        print("Meta Muse Video 2 (30s Native Audio):", META_MUSE_VIDEO_2)
        print("HappyWan Special (10-45s):", HAPPYWAN_SPECIAL_SEC)
        print("PixVerse V7 Special (10-60s):", PIXVERSE_V7_SPECIAL)
        print("Kling 4.5 (10-45s):", KLING_45)
        print("LJ image2.6:", LJ_IMAGE_26)
        sys.exit(0)
    catalog = list_models()
    print("Enabled models count:", len(catalog.get("data", [])))
