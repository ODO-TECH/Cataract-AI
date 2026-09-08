---
name: cataract-ai
description: "Route image questions through the smallest accurate pipeline: PaddleOCR or MinerU for text and documents, Qwen3-VL (or any OpenAI-compatible vision model) for scene understanding, grounding, counting, relations, and global composition. Use when an agent must inspect images, screenshots, scans, tables, PDFs, handwriting, UI, objects, people, or visual layout while avoiding unnecessary VL calls."
---

# Cataract AI

Use this skill as a query-aware visual toolchain. Do not send every image to a general VL model. First classify the request, then select OCR, MinerU, VL, or a composed pipeline. Preserve coordinates, confidence, and uncertainty so the language model can resolve references such as "她" or "那个东西".

## Provider configuration

Ask for provider settings on first use when they are missing. Never print or commit API keys.

- VL defaults: SiliconFlow OpenAI-compatible API, Qwen3-VL-30B-A3B (the exact model id is configurable).
- OCR defaults: local PaddleOCR v6; use its Python API or a user-supplied command/HTTP endpoint.
- Document OCR/layout: MinerU, when installed, for PDFs and complex scanned documents.
- Any OpenAI-compatible endpoint is supported by setting `base_url`, `api_key_env`, and `model`.

Run `python scripts/configure.py` to create a local JSON config. The script prompts for API URL, model, and the environment-variable name containing the key. Prefer environment variables such as `SILICONFLOW_API_KEY`; do not put the secret in Git.

## Routing workflow

1. Inspect the user request and classify the required evidence:
   - **OCR**: exact text, numbers, code, handwriting, names, dates, or transcription.
   - **MinerU**: PDF/scanned document extraction, layout, tables, formulas, or multi-page structure.
   - **VL**: objects, counting, colors, people, spatial relations, actions, diagrams, screenshots, or composition.
   - **Hybrid**: OCR/MinerU plus VL when text must be related to visual entities or layout.
2. Build or reuse a low-cost scene index when the question contains references ("she", "that object", "left one") or needs global context. The index should contain entity ids, bounding boxes, coarse labels, relations, and global layout attributes. It is not a full caption.
3. Call the selected pipeline with the original user question. For VL, pass the image and a focused instruction. For OCR, preserve raw text, bounding boxes, reading order, confidence, and table structure.
4. If a result is low-confidence, ambiguous, or missing a relation, crop the relevant region and retry at higher resolution. Do not silently invent characters or digits.
5. Combine evidence in the language model and answer the user. State uncertainty when identity, handwriting, or low-resolution text cannot be verified.

## Selection rules

Prefer OCR for “what does it say”, exact field extraction, code, receipts, IDs, and tables. Prefer VL for “what/where/how many/what color”, object relations, actions, people, UI controls, and whole-image composition. Use both when a question crosses modalities, for example “which student has a score below 60?” or “what is written on the sign the person is holding?”.

Do not use VL as a substitute for exact OCR. Do not use OCR to answer purely visual questions. For a question such as “is this suitable as a meme?”, retain global composition, dominant colors, subject placement, text-safe blank space, contrast, and expression; object labels alone are insufficient.

## Output contract

Normalize tool results into evidence with this shape when possible:

```json
{
  "source": "ocr|mineru|vl",
  "answer": "...",
  "entities": [{"id": "person_1", "label": "girl", "bbox": [0, 0, 0, 0]}],
  "relations": [{"subject": "object_1", "predicate": "held_by", "object": "person_1"}],
  "text": [{"value": "...", "bbox": [0, 0, 0, 0], "confidence": 0.0}],
  "global": {"layout": "...", "empty_regions": [], "dominant_colors": []},
  "uncertain": []
}
```

Keep raw OCR text available for verification. Treat model-generated identity labels as hypotheses unless supported by text, a known reference set, or high-confidence visual evidence.

## Scripts and references

- `scripts/configure.py`: create local provider configuration without storing secrets in source control.
- `scripts/openai_vision.py`: send an image and focused question to any OpenAI-compatible vision endpoint.
- `references/providers.md`: provider, routing, and local PaddleOCR/MinerU integration notes.

When a provider-specific detail is needed, read `references/providers.md`; do not load it for a simple routing decision.
