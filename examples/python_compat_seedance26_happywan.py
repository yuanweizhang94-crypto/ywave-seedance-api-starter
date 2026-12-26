#!/usr/bin/env python3
"""Zero-dependency Python client for Seedance 2.6 Flash (/api/compat/v3) & HappyWan (/api/compat/v1).

Usage:
    python3 examples/python_compat_seedance26_happywan.py --dry-run
    YWAVE_API_KEY=your_key python3 examples/python_compat_seedance26_happywan.py --list-models
    YWAVE_API_KEY=your_key python3 examples/python_compat_seedance26_happywan.py --submit seedance26
    YWAVE_API_KEY=your_key python3 examples/python_compat_seedance26_happywan.py --submit happywan
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import uuid
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# Overseas / Global servers: use https://studio.imzyw.com/api/open/v1 (see python_ywave_native.py, same API key).
VOLC_BASE = os.getenv("YWAVE_VOLC_BASE", "https://yw.ljvideo.cn/api/compat/v3")
NEWAPI_BASE = os.getenv("YWAVE_NEWAPI_BASE", "https://yw.ljvideo.cn/api/compat/v1")
VOLC_TASK_PATH = os.getenv("YWAVE_VOLC_TASK_PATH", "/contents/generations/tasks")
NEWAPI_VIDEO_PATH = os.getenv("YWAVE_NEWAPI_VIDEO_PATH", "/videos/generations")

# Verified live public model IDs (2026-12-26):
SEEDANCE_26_FLASH = "model-392400771926196214"   # 720P 0.12 cr/s (~$0.023/s, 4–30s; ref video same price)
SEEDANCE_26_SUPER = "model-1797839494588339"     # 720P 5.00 cr/run (~$0.032/s @ 30s; 30 ref imgs + 10 ref vids + 10 ref audios)
META_MUSE_VIDEO_2 = "model-394873088030400010"   # 720P 4–30s Native Synced Audio — flat 1.90 cr (~$0.37)
HAPPYWAN_SPECIAL = "model-388373234946412546"    # 10–45s: 480P 0.12 / 720P 0.18 / 1080P 0.30 cr/s
PIXVERSE_V7 = "model-1797423901545409"           # 10–60s: 480P 0.115 / 720P 0.207 / 1080P 0.345 cr/s
KLING_45 = "model-390902319505469232"            # 10–45s: 480P draft 0.184 -> 1080P 0.6325 cr/s
BANANA_3 = "model-1796815661017002"              # 香蕉 3: 1K 0.345 / 2K 0.46 / 4K 0.69 cr


def build_seedance26_request(prompt: str) -> tuple[str, dict]:
    """Volcengine Ark compatible (/api/compat/v3) payload for Seedance 2.6 Flash.

    Verify exact task path and optional fields in https://yw.ljvideo.cn/api-docs.
    """
    return f"{VOLC_BASE}{VOLC_TASK_PATH}", {
        "model": SEEDANCE_26_FLASH,
        "content": [{"type": "text", "text": prompt}],
    }


def build_happywan_request(prompt: str, duration: int = 20, resolution: str = "720p") -> tuple[str, dict]:
    """New API compatible (/api/compat/v1) payload for HappyWan (10–45s single shot).

    Verify exact task path and optional fields in https://yw.ljvideo.cn/api-docs.
    """
    return f"{NEWAPI_BASE}{NEWAPI_VIDEO_PATH}", {
        "model": HAPPYWAN_SPECIAL,
        "prompt": prompt,
        "duration": duration,
        "resolution": resolution,
    }


def _request_json(url: str, method: str = "GET", body: dict | None = None, idem_key: str | None = None) -> dict:
    api_key = os.getenv("YWAVE_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Set YWAVE_API_KEY first (create at https://yw.ljvideo.cn/developer)")
    headers = {"Authorization": f"Bearer {api_key}"}
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        headers["Idempotency-Key"] = idem_key or f"py-{uuid.uuid4()}"
        data = json.dumps(body).encode("utf-8")
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"HTTP {exc.code} from {url}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error calling {url}: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Print endpoints & payloads without calling API")
    parser.add_argument("--list-models", action="store_true", help="Call GET /api/compat/v3/models")
    parser.add_argument("--submit", choices=["seedance26", "happywan"], help="Submit a real paid generation task")
    parser.add_argument(
        "--prompt",
        default="Cinematic slow dolly-in shot of a ceramic coffee mug on a sunlit wooden counter, 720p",
    )
    parser.add_argument("--duration", type=int, default=20, help="Duration in seconds (HappyWan 10–45s)")
    parser.add_argument("--resolution", default="720p", choices=["480p", "720p", "1080p"])
    args = parser.parse_args()

    if args.dry_run or (not args.list_models and not args.submit):
        sd_url, sd_body = build_seedance26_request(args.prompt)
        hw_url, hw_body = build_happywan_request(args.prompt, args.duration, args.resolution)
        print("DRY RUN — Seedance 2.6 Flash (/api/compat/v3):")
        print("  POST", sd_url)
        print(" ", json.dumps(sd_body, ensure_ascii=False))
        print("DRY RUN — HappyWan Special (/api/compat/v1):")
        print("  POST", hw_url)
        print(" ", json.dumps(hw_body, ensure_ascii=False))
        return 0

    if args.list_models:
        data = _request_json(f"{VOLC_BASE}/models")
        ids = [m.get("id") for m in data.get("data", [])[:15]]
        print(f"Found {len(data.get('data', []))} compatible models. Sample:", ids)

    if args.submit == "seedance26":
        url, body = build_seedance26_request(args.prompt)
        res = _request_json(url, method="POST", body=body, idem_key=f"sd26-{uuid.uuid4()}")
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.submit == "happywan":
        url, body = build_happywan_request(args.prompt, args.duration, args.resolution)
        res = _request_json(url, method="POST", body=body, idem_key=f"hw-{uuid.uuid4()}")
        print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
