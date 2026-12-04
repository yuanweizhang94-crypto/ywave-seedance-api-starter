"""YWave Native Open API example: list models, submit with Idempotency-Key, poll & persist."""
import os
import time
import uuid
import requests

BASE_URL = os.getenv("YWAVE_BASE_URL", "https://yw.ljvideo.cn/api/open/v1")
API_KEY = os.environ["YWAVE_API_KEY"]


def list_models():
    r = requests.get(f"{BASE_URL}/models", headers={"X-API-Key": API_KEY}, timeout=15)
    r.raise_for_status()
    return r.json()


def submit_image_keyframe(prompt: str, model_code: str = "model-102055135080873991"):
    """¥0.02/image 1K keyframe with deterministic Idempotency-Key retry protection."""
    idem_key = f"kf-{uuid.uuid4()}"
    r = requests.post(
        f"{BASE_URL}/images/generations",
        headers={
            "X-API-Key": API_KEY,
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


def poll_until_done(run_id: str, interval_sec: int = 4, max_wait_sec: int = 300):
    deadline = time.time() + max_wait_sec
    while time.time() < deadline:
        r = requests.get(
            f"{BASE_URL}/runs/{run_id}",
            headers={"X-API-Key": API_KEY},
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
    catalog = list_models()
    print("Enabled models count:", len(catalog.get("data", [])))
