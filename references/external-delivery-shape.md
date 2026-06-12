# External Delivery Shape

Use this reference to shape the user-facing answer after the internal diagnosis is complete.

The external shape should make the skill feel useful and shareable without flattening the diagnosis into a rigid template.

The external shape is powered by the internal original image DNA card, but should not expose the full DNA card by default.

## Core Shape

Default output has two layers:

1. `视觉诊断单`: compact, shareable, understanding-first.
2. `执行处方`: practical, copyable, action-first.

The diagnosis card explains what is wrong and what not to destroy.

The execution prescription explains how to make the next version.

## What Each Layer Does

### 视觉诊断单

Use for:

- main diagnosis;
- image task or stated-use fit;
- what to preserve;
- effect/failure tension;
- main disease;
- next route;
- misdiagnosis warning;
- success standard.

Keep it compact. It should be possible to turn this layer into a visual infographic card later.

### 执行处方

Use for:

- prompt blueprint summary;
- image-to-image prompt;
- positive text-to-image prompt;
- manual production checklist;
- model-use notes and drift risks;
- follow-up standard.

This layer can be longer because the user copies and edits it.

## Default Field Set

Use these fields as a flexible menu, not a mandatory form.

For `视觉诊断单`, usually include:

- `图像任务`: what this image appears to be trying to do, or the user's stated use.
- `主治结论`: one memorable diagnosis with visible evidence.
- `先别动`: 2-4 core assets or source values to preserve.
- `保留 / 去掉`: effective signal vs failure signal.
- `主病因`: the one problem to treat first.
- `建议路径`: one main route and why.
- `误诊提醒`: the repair direction that would make it worse.
- `复诊标准`: how to know the next version is repaired, not merely prettier.

These fields should be distilled from the DNA card, not filled as generic labels.

For `执行处方`, include only useful sections:

- `Prompt 蓝图`: output target, fidelity level, composition skeleton, locks, allowed changes, manual boundary.
- `图生图 Prompt`: complete copyable prompt when image-to-image is useful.
- `文生图 Prompt`: complete copyable positive prompt when text-to-image or visual-base generation is useful.
- `后期处理`: exact text, QR, logos, data, UI copy, claims, packaging, prices, dates, legal/regulated content.
- `使用注意`: likely ways the model would create a prettier but wrong image, kept outside text-to-image prompt bodies.

The execution prescription should translate DNA into action:

- image-to-image: edit instructions over the source DNA;
- text-to-image: positive reconstruction blueprint from the source DNA;
- manual production: risk and text/information DNA.

## Dynamic Field Rules

Do not force every field into every answer.

Include `信息/元素提取` when:

- text, product claims, data, UI, story, or multiple assets drive the diagnosis.

Include `用途匹配` when:

- the user states a use;
- the visible image only partly fits or conflicts with that use.

Include `后期处理` when:

- exact text, typography, QR, logo, UI copy, data, date, price, packaging copy, legal/medical/financial claim, or product specification matters.

Include both prompts when:

- the user asks for repair/generation help;
- both routes are useful for different output targets.

Omit prompt sections only when:

- generation is unsafe, useless, or would mislead the user about what can be produced.

## Non-Rigid Wording

The section names can stay stable, but the content must be image-specific.

Avoid:

- same diagnosis phrasing for every image;
- same prompt opening for every image;
- making every image sound commercial;
- medical metaphor overload;
- exposing every internal step.

Prefer:

- one sharp diagnosis line;
- concrete visible evidence;
- a compact tension sentence;
- route-first repair;
- prompt blueprint embedded into natural prompt language.

## Shareable Card Constraint

The `视觉诊断单` should be short enough to fit on a single card if later visualized.

Target:

- 1 diagnosis line;
- 1 task line;
- 2-4 preserve items;
- 1 preserve/remove tension;
- 1 main disease;
- 1 route;
- 1 misdiagnosis warning;
- 1 success standard.

Do not include full prompts on the shareable card.

## Execution Prescription Constraint

The `执行处方` may be longer, but it must remain directly usable.

Every complete prompt should include:

- output target;
- fidelity level in plain language;
- aspect ratio/crop intent;
- composition skeleton;
- source locks;
- visual operations;
- manual-production boundary;
- manual-production boundary.

For text-to-image specifically:

- the copyable prompt body should say what the target image should contain and how it should be organized;
- do not include `不要`, `禁止`, `避免`, negative prompt lists, or unwanted objects inside the prompt body;
- translate risks into positive structures such as clean placeholders, text-safe areas, stable subject relationships, believable materials, grouped supporting elements, and manually finished information zones;
- put drift risks and production warnings in `使用注意` or `后期处理`.

## If The User Asks For Visual Form

If the user asks for a visual, infographic, card, or diagnosis sheet:

- first create the content structure;
- then design the visual card;
- keep the card to the diagnosis layer;
- put long prompts outside the card as execution text.

Do not use AI image generation as a requirement for the diagnosis card. A designed information card, markdown card, slide, or simple layout is enough.
