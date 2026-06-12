# AI Image Diagnosis / AI 坏图诊断室

AI Image Diagnosis is a Codex skill for diagnosing AI-generated or AI-assisted images that feel off, generic, cheap, over-polished, or hard to improve.

It is not a generic prompt enhancer. It first reads the image as a task, identifies what should be preserved, finds the real failure mode, and then gives a repair route, image-to-image prompt, text-to-image prompt, manual-production boundary, and optional visual diagnosis cards.

## What It Does

- Diagnoses why an AI image feels wrong.
- Infers the image type, task, audience, and likely use.
- Preserves the original image DNA instead of blindly making everything cleaner.
- Selects the right repair route: image-to-image, text-to-image, manual layout, split assets, reference gathering, or stop generating.
- Produces complete image-to-image and text-to-image prompts when useful.
- Can render three shareable PNG cards:
  - verdict card;
  - evidence card;
  - execution card.

## Example Visual Output

![Verdict card](examples/outputs/sample-01-verdict.png)

![Evidence card](examples/outputs/sample-02-evidence.png)

![Execution card](examples/outputs/sample-03-execution.png)

## Directory Structure

```text
ai-image-diagnosis/
├── SKILL.md
├── agents/
├── references/
├── scripts/
│   └── render_visual_diagnosis.py
├── examples/
│   ├── sample-social-carousel.png
│   ├── social-carousel-visual-payload.json
│   └── outputs/
├── requirements.txt
└── README.md
```

## Install As A Codex Skill

Copy this folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R ai-image-diagnosis ~/.codex/skills/
```

Then use it by asking Codex to diagnose an uploaded or referenced image.

## Render The Visual Diagnosis Cards

The renderer consumes a structured JSON payload and exports three PNG files.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/render_visual_diagnosis.py examples/social-carousel-visual-payload.json --out-dir examples/outputs --prefix sample
```

Requirements:

- Python 3.10+
- Pillow
- Google Chrome, Chromium, or Microsoft Edge installed locally

The renderer preserves the source image ratio in the evidence card. It does not crop the original image as the main evidence view.

## RedSkill Note

Some platforms expect the entry file to be named exactly `skill.md` in lowercase. Codex skills normally use `SKILL.md`.

If RedSkill reports “missing skill.md”, use the prepared RedSkill package in:

```text
release/redskill/ai-image-diagnosis/
```

or rename `SKILL.md` to `skill.md` before uploading to that platform.

## Privacy

Do not publish private, client, personal, or sensitive images in examples. The included sample image is synthetic and only demonstrates layout behavior.

## License

MIT. See `LICENSE`.
