# Prompt Blueprint Layer

Use this reference after diagnosis and before writing image-to-image or text-to-image prompts. Its job is to translate the diagnosis into a generative blueprint.

The blueprint is not a rigid template for public wording. It is an internal checklist that makes prompts complete, source-preserving, and adaptable.

## Core Principle

Diagnosis tells what is wrong.

Blueprint tells what image should be generated or edited.

Do not let prompts remain at the level of advice such as "make it more trustworthy" or "improve composition". Convert the advice into visual structure, preservation locks, allowed changes, manual-production boundaries, and model-readable positive wording.

## Blueprint Inputs

Before writing a prompt, collect:

- original image DNA card;
- stated user use and visible image job;
- output target;
- aspect ratio and crop intent;
- composition skeleton;
- primary subject and identity/product/story locks;
- supporting elements and their relationships;
- visual temperament and effective signal;
- failure signal to reduce;
- asset fate and claim fate;
- fidelity level;
- allowed change range;
- manual-production boundary;
- success check.

The DNA card is the source of truth. Do not invent a new source structure in the prompt unless the route is `low fidelity / same-origin rebuild`, `重做`, or the user explicitly asks for a new direction.

## Output Target

Choose the output target before writing the prompt:

- `final repaired image`: useful when no exact text/data/claims are required and image generation can complete the asset.
- `image-to-image repair`: useful when the source image should survive and only local/scoped changes are needed.
- `same-origin rebuild`: useful when the current direction is valid but the image needs a cleaner reconstruction.
- `text-safe visual base`: useful for posters, covers, ads, product visuals, event images, and anything with final text handled later.
- `product/background asset`: useful when the product or scene should be generated separately from typography.
- `style/reference exploration`: useful when the user needs direction but not final production.
- `manual-production only`: useful when generation would create fake data, fake UI, false claims, or identity risk.

## Fidelity Level

Choose one fidelity level:

### High Fidelity

Use when identity, product, composition, or story must remain very close to the uploaded image.

Lock:

- subject identity;
- aspect ratio and crop;
- main composition;
- product/person/character category;
- key pose or action;
- primary color mood;
- source value.

Allowed changes:

- light, material, local clutter, readability, local detail, controlled background cleanup.

### Medium Fidelity

Use when the image direction should remain but layout, hierarchy, scene clarity, or supporting assets can change.

Lock:

- main subject or concept;
- visual temperament;
- key information assets;
- primary intent.

Allowed changes:

- grouping, spacing, supporting objects, background organization, camera emphasis, text-safe areas.

### Low Fidelity / Same-Origin Rebuild

Use when the source is useful as a concept but not as a composition.

Lock:

- core premise;
- subject/product/story identity;
- intended use;
- effective signal.

Allowed changes:

- composition, scene, supporting elements, crop, visual system.

Do not call this "preserve original" without saying what can change.

## Composition Skeleton

Describe the source structure in relationships rather than exact coordinates:

- image ratio and orientation;
- first-read element;
- second-read element;
- foreground / midground / background;
- left/right/top/bottom visual weight;
- subject direction or gaze/action;
- text-safe or information zones;
- important negative space;
- crop risks.

Good:

```text
vertical 3:4 frame; a single armored figure stands near the center, back to camera; strong light enters from upper left; floating panels sit around the figure; glowing plants fill the foreground.
```

Bad:

```text
make composition better, cinematic, detailed.
```

Use the composition DNA, reading DNA, and relationship DNA together. Composition says where things are; reading and relationship explain why they are there.

## Visual Mechanism Translation

Convert abstract diagnosis into visible mechanisms.

- `trustworthy`: clear source, restrained hierarchy, believable material, fewer fake badges, verified claims handled manually.
- `premium`: restraint, material truth, purposeful negative space, specific product memory, not generic gloss.
- `cute but useful`: friendly character supports product/action, not decoration that hides the task.
- `cinematic with story`: a readable action beat, camera intention, foreground/background causality.
- `low-price but not scammy`: strong price/action remains, fake proof and claim overload are reduced.
- `handmade but clear`: rough evidence remains, only message-blocking clutter is repaired.
- `weird but intentional`: key contradiction remains, random symbols are removed.
- `real photo`: ordinary texture remains, focus/light/crop guide attention without staging.

## Asset Fate In Prompt

A prompt should reflect asset fate:

- core assets: explicitly lock;
- supporting assets: reorganize or clarify;
- noise assets: weaken, merge, or omit;
- risk assets: verify, rewrite, manually add, or remove;
- optional assets: include only if they help the chosen purpose.

Do not include every visible element in a text-to-image prompt. Including noise assets makes the next image fail in the same way.

Use DNA to decide what text-to-image must reconstruct:

- task DNA: why the image exists;
- subject DNA: what the model must depict;
- relationship DNA: how elements interact;
- composition DNA: source skeleton;
- reading DNA: information hierarchy;
- style/emotion/medium DNA: source temperament;
- useful imperfection DNA: what not to over-polish;
- risk DNA: what must be handled manually or translated into safe positive structures.

## User Editable Completeness

Prompts should be complete enough to use directly, but not so rigid that users cannot adapt them.

Use:

- strong locks for identity/product/story;
- flexible language for layout and supporting elements;
- 2-4 primary operations, not a dozen small edits;
- clear manual-production boundary;
- concise drift-risk notes outside the copyable text-to-image prompt.

Avoid:

- exact percentages and coordinates;
- too many equal-priority instructions;
- contradictory "keep everything but redesign everything";
- negative-only prompts;
- text-to-image prompt bodies that include "do not", "avoid", "no", "禁止", "不要", or lists of unwanted elements;
- style stacks that replace the source idea.

## Positive Text-To-Image Policy

Text-to-image prompt bodies should describe the image that should exist, not the image that should not exist.

Reason:

- many image models treat negative words as weak content signals;
- naming an unwanted element can summon it back into the image;
- text-to-image cannot see the source, so the prompt must spend its budget on reconstructing source DNA and desired visual mechanisms.

Keep these outside the copyable text-to-image prompt body:

- `不要`, `禁止`, `避免`, `不要出现`;
- negative prompt lists;
- "fake text", "fake QR", "wrong logo", "bad anatomy", "messy layout" as unwanted objects;
- long lists of failure modes.

Translate risks into positive generation language:

- instead of "no fake QR code": "a clean square information placeholder reserved for a manually added QR code";
- instead of "do not generate final text": "clear title-safe and footer-safe areas with simple placeholder blocks for later typography";
- instead of "avoid clutter": "grouped supporting elements with open breathing space around the primary subject";
- instead of "do not change identity": "same person/character/product category, same silhouette, same pose logic, same source temperament";
- instead of "no fake UI data": "structured interface cards and chart areas with neutral placeholder lines, prepared for later real data labels";
- instead of "avoid over-polish": "retain handmade line texture, casual realism, low-price urgency, or collage roughness as the source value requires".

It is fine to explain drift risks to the user outside the prompt, especially in `使用注意`, `后期处理`, or `复诊标准`.

## Blueprint Output Shape

Internally structure prompts around these ideas, but vary the public wording:

```text
输出目标：{target}
保真等级：{high/medium/low and what that means}
构图骨架：{relationship-based source structure}
主体锁定：{identity/product/story locks}
关系锁定：{subject-text-background-prop relationships that must remain or become clearer}
阅读顺序：{first-read / second-read / proof-support / action / restriction}
有效信号：{what must survive}
主要修复：{2-4 visual operations}
可变化：{what may be reorganized}
后期边界：{manual-production assets}
使用注意：{drift risks and manual-production notes, outside text-to-image prompt body}
```

The public prompt can be a paragraph, but it must contain these decisions. For text-to-image, the copyable prompt body should be positive; use a separate note for drift risks.

## Special Cases

### User Stated Purpose

If the user stated a purpose, prompts should adapt to that purpose.

Example:

- same portrait as "profile photo": lock identity and crop;
- as "fashion campaign": clarify styling, brand mood, copy-safe space;
- as "social cover": add thumbnail hook and title-safe area.

### Exact Text / Data / QR / Claims

Do not rely on the image model to generate final accurate text, data, QR codes, labels, UI copy, product claims, medical/financial/legal statements, or exact packaging text.

Instead:

- generate a clean visual base;
- create placeholders or safe areas;
- add exact information manually.

However, do not omit these information assets from the blueprint. For text-to-image, state what each text layer is for and what exact content should be manually placed later. If the user/tool supports reliable text generation, optionally provide a separate `含文字尝试版` prompt, but still warn that production text needs checking.

For text-heavy images, the text-to-image blueprint should include:

- main title content;
- subtitle or campaign line;
- key offer, fact, or promise;
- proof or support points;
- audience or use scene;
- CTA or action path;
- restrictions, dates, price, product specs, package text, legal or regulated claims;
- which items are manual-production assets.

When writing the text-to-image prompt body, describe the visible structure that supports those information assets:

- title area, subtitle area, proof/support area, product area, CTA area, footer or restriction area;
- relative hierarchy and reading order;
- clean placeholder blocks, label panels, or safe spaces for exact text;
- visual relationship between text zones and subject/product/character.

Put exact production text in a separate `后期处理` or `信息资产` section unless the user explicitly asks for a text-generation attempt.

### Reference Needed

If a prompt would require guessing the user's taste, audience, or benchmark, name the uncertainty and provide 1-2 alternative blueprint directions rather than one overconfident prompt.

### Not Worth Preserving

If the source has no useful structure, identity, memory point, or intent, do not force a fidelity lock. Recommend rebuild and only preserve the useful premise, if any.

## Image-To-Image vs Text-To-Image Difference

Do not write these two prompts as if they were the same.

### Image-To-Image

The model sees the source. The prompt should behave like an editing instruction:

- lock source DNA;
- state edit strength;
- name the specific regions or relationships to adjust;
- keep the number of main operations small;
- forbid full repainting, identity drift, layout drift, and fake production text.

It does not need to restate every visible text or object unless that element is a risk or lock.

### Text-To-Image

The model does not see the source. The prompt should behave like a reconstruction blueprint:

- restate necessary source DNA;
- describe the composition skeleton;
- describe subject/support/background relationships;
- describe reading order and text/information hierarchy;
- state actual text/content assets when relevant;
- route exact text, data, QR, logo, claims, and packaging copy to manual production unless reliable text generation is intended;
- omit noise DNA that should not be repeated;
- use positive target-state wording only in the copyable prompt body;
- move drift risks and negative wording to notes outside the prompt.

### Text-To-Image Output Versions

When prompt length or model compliance may be an issue, provide two versions:

1. `完整施工版`: source-preserving, includes task, ratio, subject, relationship, composition, reading hierarchy, style/emotion/medium DNA, useful imperfection, and production boundaries.
2. `精简生成版`: shorter positive prompt for first-pass generation, keeping only the most important source locks and visual mechanism.

Do not make the short version generic. It must still preserve the source's task, subject, relationship, composition, and temperament.
