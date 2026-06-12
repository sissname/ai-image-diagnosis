# Visual Output System

Use this reference when the user wants the diagnosis returned as visual images, diagnosis cards, shareable cards, or an automated report.

The visual output is not a decorative restyling of the text answer. It is a second product layer that turns the diagnosis into three readable images.

## Core Product Rule

Return three visual outputs when useful:

1. `判决卡`: what disease the image has and why it matters.
2. `证据卡`: visible proof on or near the original image.
3. `执行卡`: what to preserve, fix, handle manually, and which prompts to use.

All three cards use the same width. Card height is content-adaptive.

Do not force every diagnosis into a fixed 3:4 card. A real diagnosis can be short, medium, or long.

## Information Hierarchy

### Card 1: 判决卡

Purpose: shareable main judgment.

Priority:

1. diagnosis name;
2. one sharp verdict line;
3. image task or stated-use fit;
4. main disease;
5. what not to change;
6. misdiagnosis warning;
7. follow-up standard.

Demote:

- case ID;
- report labels;
- decorative metadata;
- long role or standard explanations.

The verdict line should often be more important than the case metadata.

### Card 2: 证据卡

Purpose: prove the diagnosis came from the uploaded image.

Rules:

- The original image must be shown as one complete image in its original aspect ratio. This is the default and should not be replaced by a crop.
- Crops, close-ups, or detail enlargements are optional supplements only. They may appear after the complete image, never instead of the complete image.
- Do not auto-crop a local area as the main evidence view. Auto-cropping is too easy to get wrong and can hide the relationship that caused the diagnosis.
- If precise problem locations are known, show 3-5 numbered evidence points on the image.
- If locations are uncertain, do not fake annotation. Use a `问题清单卡` variant with the original image and a list of evidence statements below.
- Do not let annotation points become decoration. Every point must correspond to one evidence sentence.
- If the original image is very tall, wide, or dense, still show the full image first at its true ratio. Add optional close-up crops only as an enhancement when necessary.

### Card 3: 执行卡

Purpose: help the user act.

Priority:

1. recommended route;
2. preserve;
3. fix focus;
4. manual production;
5. image-to-image prompt;
6. text-to-image prompt;
7. usage notes;
8. follow-up standard.

Prompt display:

- If a prompt is short, include it in full.
- If a prompt is long, include a clear visual summary in the card and provide the complete prompt in text after the images.
- If the user explicitly asks for complete prompts on the image, include the full prompt and allow the execution card to grow.

## Scene-Based Module Mapping

Choose modules based on the image type and stated use.

### Text Poster / Social Carousel / Event Flyer

Diagnosis modules:

- information hierarchy;
- title / subtitle / CTA;
- proof or promise;
- platform hook;
- final text and layout boundary.

Evidence modules:

- title area;
- proof/support area;
- subject or case evidence area;
- CTA or action area.

Execution modules:

- content reorder;
- title sharpening;
- case/proof placement;
- manual typography;
- image-to-image prompt for visual system repair;
- text-to-image prompt for same-origin visual direction only.

### Product / Ecommerce / Commercial Poster

Diagnosis modules:

- product truth;
- material and scale;
- selling reason;
- claim and package risk;
- conversion hierarchy.

Evidence modules:

- product body;
- package/label;
- benefit or price zone;
- background or prop relationship.

Execution modules:

- product lock;
- material repair;
- selling hierarchy;
- manual price/claim/logo;
- image-to-image prompt preferred when product is visible.

### Portrait / Avatar / Fashion Photo

Diagnosis modules:

- identity preservation;
- face/body geometry;
- light and lens realism;
- styling and mood;
- background support.

Evidence modules:

- face/hairline;
- pose/body proportion;
- light direction;
- crop and gaze.

Execution modules:

- identity lock;
- light/crop repair;
- texture realism;
- image-to-image prompt preferred;
- text-to-image only when identity is fictional or not important.

### UI / Dashboard / Infographic

Diagnosis modules:

- task logic;
- component credibility;
- data/source credibility;
- hierarchy and scanning;
- final production boundary.

Evidence modules:

- navigation/task entry;
- primary metric or chart;
- component state;
- fake data or label risk.

Execution modules:

- structure first;
- component hierarchy;
- data/manual labels;
- generation as visual reference only;
- final UI/data must be manually produced.

### Collage / Meme / Handmade / Weird Image

Diagnosis modules:

- core absurd premise;
- memory point;
- useful roughness;
- rule of the weird world;
- legibility.

Evidence modules:

- main contradiction;
- roughness that works;
- randomness that weakens;
- reading blockage.

Execution modules:

- preserve weirdness or handmade value;
- remove only noise;
- clarify rule and reading order;
- avoid over-polish.

## Adaptive Layout Rules

Use the same brand system across cards:

- cream paper;
- black type;
- red diagnosis marks;
- minimal yellow warning strip;
- editorial/audit feel;
- no medical Rx, no hospital style, no cute sticker palette.

But adapt card modules:

- Short diagnosis: larger typography, more whitespace.
- Long diagnosis: smaller field blocks, card grows vertically.
- Wide source image: show the full wide image at its true ratio, then evidence list below.
- Tall source image: show the full tall image at its true ratio; card grows vertically.
- Dense or ultra-long source image: show the full image first; add optional detail crops only as extra evidence modules, not as a replacement.
- No confident annotation coordinates: use evidence list, not fake pins.
- Dense prompts: show summary in card unless user requests full prompt on image.

## Structured Visual Payload

When visual output is requested, produce or internally assemble a payload like:

```json
{
  "case_id": "CASE-008",
  "image_path": "/absolute/path/to/source.png",
  "full_image_required": true,
  "detail_crops": [],
  "scene_type": "social_carousel",
  "image_task": "小红书 REDSkill 首发图文",
  "diagnosis_name": "功能说明书症",
  "verdict": "讲清楚了，但没人想把坏图丢过来。",
  "severity": "中度偏高",
  "main_disease": "能力说明早于案例证据，用户缺少第一眼证明。",
  "preserve": ["黑红米白系统", "坏图诊断室概念", "8 页 carousel 节奏"],
  "fix_focus": ["把真实诊断样例提前", "让图上证据成为第二眼"],
  "misdiagnosis_warning": "别继续把它修成更干净的产品说明书。",
  "review_standard": "用户看完前两页就想发图测试。",
  "evidence_points": [
    {"id": "01", "text": "首图标题有痛点，但诊断结果还没直接出现。", "x": 12, "y": 14},
    {"id": "02", "text": "第 2-3 页解释概念，真实案例证据应更早出现。", "x": 38, "y": 16}
  ],
  "route": "内容重排，不是视觉重做",
  "actions": [
    {"title": "保留", "body": "保留黑红米白视觉系统。"},
    {"title": "提前", "body": "把真实坏图诊断案例提前到第 2 页。"}
  ],
  "image_to_image_prompt": "...",
  "text_to_image_prompt": "...",
  "prompt_display": "full"
}
```

The visual renderer should consume this payload and create three PNG files.

`full_image_required` defaults to true. If `detail_crops` are provided, they are rendered only as supplementary modules after the complete source image. A crop must not become the evidence card's only image unless the user explicitly asks for a cropped diagnostic image.

## Quality Gate

A visual output fails if:

- the evidence card replaces the complete source image with only a crop;
- the original image ratio is distorted;
- evidence points do not correspond to evidence text;
- case labels visually overpower the diagnosis;
- card 1 does not make the diagnosis immediately clear;
- card 2 does not prove the diagnosis;
- card 3 does not give a concrete next action;
- every image type receives the same fields;
- long prompts make the card unreadable without a deliberate reason.
