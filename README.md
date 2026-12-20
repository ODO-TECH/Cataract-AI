# Cataract AI

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)


Query-aware multimodal vision routing for OCR, vision-language models, and document parsing.

Cataract AI chooses the smallest accurate pipeline for each image question instead of sending every image to a general-purpose vision model. It supports PaddleOCR v6 for exact text, MinerU for complex documents, and Qwen3-VL or any OpenAI-compatible vision endpoint for visual reasoning.

中文文档：[README.zh-CN.md](README.zh-CN.md)

## What it does

- Routes exact transcription and field extraction to OCR.
- Routes PDFs, scans, tables, formulas, and reading order to MinerU.
- Routes object detection, counting, colors, spatial relations, UI, and composition to VL.
- Composes OCR and VL for questions that need both text and visual context.
- Preserves bounding boxes, confidence, relations, and uncertainty for follow-up checks.
- Supports configurable OpenAI-compatible `base_url` values, including SiliconFlow.

## Default providers

- VL: SiliconFlow with `Qwen/Qwen3-VL-30B-A3B-Instruct` (model id is configurable).
- OCR: local PaddleOCR v6.
- Documents: MinerU when installed.

## Installation and configuration

Copy this skill into your Codex skills directory, or use the repository directly during development. Configure providers interactively:

```powershell
python scripts/configure.py
```

The configuration wizard asks for the VL endpoint, model, API key, PaddleOCR command, and MinerU command. The local configuration is written to `~/.noCataract.json` and is ignored by Git. API keys can also be supplied through the environment variable selected during setup.

To make a direct VL request:

```powershell
$env:SILICONFLOW_API_KEY = "your-key"
python scripts/openai_vision.py .\image.png "请统计黑板上的青蛙数量，只返回数量和置信度。"
```

Any provider implementing the OpenAI chat-completions image content format can be used by changing `base_url` and `model`.

## Routing examples

| Request | Pipeline |
| --- | --- |
| “What does this image say?” | PaddleOCR |
| “Who failed in this scanned table?” | MinerU/OCR + table structure |
| “How many frogs did the girl draw?” | VL detection and counting |
| “What color is the pen she is holding?” | Scene index + VL crop |
| “Is this suitable as a meme?” | Global VL composition analysis |

## Repository layout

```text
SKILL.md                 Skill instructions and routing policy
agents/openai.yaml       Codex UI metadata
scripts/configure.py     Interactive local provider setup
scripts/openai_vision.py OpenAI-compatible VL request helper
references/providers.md  Provider and integration notes
```

## Security

Never commit API keys, local provider configuration, or generated Python caches. `.gitignore` excludes these files. Rotate a key immediately if it is accidentally published.

## License

MITNC-1.0 (MIT + NO CLAUDE) License. See [LICENSE](LICENSE).
