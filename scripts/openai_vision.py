#!/usr/bin/env python3
"""Minimal OpenAI-compatible vision request helper (stdlib only)."""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
from pathlib import Path
from urllib.request import Request, urlopen


def local_key() -> str | None:
    path = Path.home() / ".noCataract.json"
    if not path.exists():
        return None
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
        return config.get("vl", {}).get("api_key")
    except (OSError, json.JSONDecodeError):
        return None


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("image", type=Path)
    p.add_argument("question")
    p.add_argument("--base-url", default=os.getenv("VISION_BASE_URL", "https://api.siliconflow.cn/v1"))
    p.add_argument("--model", default=os.getenv("VISION_MODEL", "Qwen/Qwen3-VL-30B-A3B-Instruct"))
    p.add_argument("--api-key-env", default=os.getenv("VISION_API_KEY_ENV", "SILICONFLOW_API_KEY"))
    p.add_argument("--max-tokens", type=int, default=800)
    args = p.parse_args()
    key = os.getenv(args.api_key_env) or local_key()
    if not key:
        raise SystemExit(f"Missing API key environment variable: {args.api_key_env}")
    mime = mimetypes.guess_type(args.image.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(args.image.read_bytes()).decode("ascii")
    payload = {"model": args.model, "temperature": 0, "max_tokens": args.max_tokens,
               "messages": [{"role": "user", "content": [
                   {"type": "text", "text": args.question},
                   {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{encoded}"}},
               ]}]}
    endpoint = args.base_url.rstrip("/") + "/chat/completions"
    req = Request(endpoint, data=json.dumps(payload).encode("utf-8"), method="POST",
                  headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urlopen(req, timeout=120) as response:
        result = json.load(response)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
