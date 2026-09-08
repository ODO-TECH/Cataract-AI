# Provider notes

## OpenAI-compatible VL endpoints

The helper posts to `<base_url>/chat/completions` and sends a base64 data URL. Configure any provider that implements the OpenAI chat-completions image content shape. Keep `base_url` without a trailing slash in config; the helper normalizes it. Provider-specific model ids vary, so treat the Qwen3-VL id as a default, not a requirement.

## PaddleOCR v6

Use PaddleOCR v6 locally for exact text. Preserve the recognizer output and coordinates rather than asking a VL model to transcribe it. For tables, pass OCR boxes to a layout/table parser before language-model reasoning. If PaddleOCR is exposed as an HTTP service, adapt the command/provider wrapper to return the normalized evidence contract in `SKILL.md`.

## MinerU

Use MinerU for PDFs and complex document layout, especially multi-page scans, tables, formulas, and reading order. Treat MinerU as the document branch of OCR, not as a replacement for object/scene reasoning. Feed extracted Markdown/JSON plus page coordinates into the language model; call VL only for figures, diagrams, or ambiguous regions.

## Routing examples

- “图片上写了什么？” -> PaddleOCR.
- “这张 PDF 的表格中谁不及格？” -> MinerU/OCR + table structure + language reasoning.
- “女孩画了几只青蛙？” -> VL object detection/counting.
- “她手里的笔是什么颜色？” -> scene index + VL crop/grounding.
- “适合做表情包吗？” -> global VL composition analysis; do not use OCR alone.
