#!/usr/bin/env python3
"""Create a local noCataract JSON config without writing API secrets."""
from __future__ import annotations

import getpass
import json
import os
from pathlib import Path


def ask(label: str, default: str = "") -> str:
    value = input(f"{label}{f' [{default}]' if default else ''}: ").strip()
    return value or default


def main() -> None:
    print("noCataract configuration (API keys stay in environment variables).")
    base_url = ask("VL OpenAI-compatible base URL", "https://api.siliconflow.cn/v1")
    model = ask("VL model", "Qwen/Qwen3-VL-30B-A3B-Instruct")
    key_env = ask("Environment variable containing the VL API key", "SILICONFLOW_API_KEY")
    api_key = getpass.getpass("VL API key (leave blank to use the environment variable): ").strip()
    ocr_command = ask("Optional PaddleOCR command (blank = local integration)")
    mineru_command = ask("Optional MinerU command (blank = auto-detect)")
    output = Path(ask("Config path", str(Path.home() / ".noCataract.json"))).expanduser()
    config = {
        "vl": {"base_url": base_url.rstrip("/"), "model": model, "api_key_env": key_env},
        "ocr": {"provider": "paddleocr6", "command": ocr_command or None},
        "mineru": {"enabled": True, "command": mineru_command or None},
        "routing": {"scene_index": True, "max_retries": 2},
    }
    if api_key:
        config["vl"]["api_key"] = api_key
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {output}")
    if not os.environ.get(key_env):
        print(f"Set the key before using VL:  $env:{key_env} = '<your-key>'")


if __name__ == "__main__":
    main()
