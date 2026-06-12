# Frontstage Output Rules

Use this file to keep the default user-facing answer useful and light.

The skill may run a complex internal diagnosis, but the default answer should help an AI image user act quickly.

## Default User Promise

The user should leave with:

- why the image feels wrong;
- what must not be changed;
- what effective signal should be preserved and what nearby failure signal should be removed;
- what to fix first;
- what the one best next route is;
- a complete executable image-to-image prompt when the original image is useful to preserve;
- a complete executable positive text-to-image prompt when a same-origin rebuild or visual base is useful;
- a clear boundary for what must be handled manually after generation;
- how to check whether the next version preserved the source.
- a compact diagnosis-card layer and a practical execution-prescription layer when both are useful.

## Default Structure

Use this structure for ordinary uploads:

```markdown
**视觉诊断单**

图像任务：{image task or stated-use fit}

主治结论：{one sharp diagnosis line}. {one sentence with visible evidence}

先别动：{2-4 core assets and existing value}

保留 / 去掉：保留 {effective_signal}；去掉 {failure_signal}

主病因：{main problem}

建议路径：{one main route}: {why}

误诊提醒：别往 {wrong repair direction}

复诊标准：{one to three checks}

**执行处方**

**信息/元素提取**
{include for text-heavy, product, UI, data, trust-sensitive, story, or complex images: the content assets and visual assets that the prompt must preserve or separate}

**Prompt 蓝图**
{include when prompt advice is useful: output target, fidelity level, composition skeleton, locks, allowed changes, manual boundary, drift risks for notes}

**图生图怎么说**
{include when image-to-image is the main route or useful secondary route. This must be a complete copyable prompt, not only advice.}

**文生图怎么说**
{include when text-to-image is the main route or useful secondary route, or when a manual-layout route still needs a generated visual base. This must be a complete copyable prompt, not only advice.}

**使用注意**
{include when needed: drift risks, manual-production limits, and exact text/data/QR/logo warnings. Do not merge this into the text-to-image prompt body.}

**后期怎么做**
{include when final text, QR codes, logos, UI copy, data, claims, dates, prices, or legal/medical/financial facts must be manually produced}
```

## Optional Short Context

Add a compressed `怎么判断的` line only when it prevents misunderstanding:

```markdown
我按「{image type / likely job}」看，主要参考「{standard}」，但放松「{standard_to_relax}」，因为 {do_not_erase_value}.
```

## What To Hide By Default

Do not show these unless the user asks for detail:

- full role list;
- full professional standards;
- full asset fate table;
- full internal case card;
- full original image DNA card;
- irrelevant route sections;
- prompt sections only when generation is truly useless or unsafe;
- long reasoning about every flaw;
- abstract design vocabulary without visible evidence.
- full execution prescription inside the shareable diagnosis card.

## What Must Still Happen Internally

Even if hidden, always run:

- original image understanding;
- original image DNA card;
- user intent and fit check;
- asset fate decision;
- effect/failure tension decision;
- intent preservation;
- professional standard selection;
- role conflict;
- repair path;
- right prescription check: disease, main medicine, secondary medicine, contraindication;
- prompt blueprint: output target, fidelity level, composition skeleton, locks, allowed changes, manual boundary, and drift risks;
- prompt execution translation;
- repair verification standard.
- external delivery split: diagnosis card vs execution prescription.

## DNA Disclosure

The original image DNA card is internal by default.

Use it to make these fields accurate:

- `先别动`;
- `保留 / 去掉`;
- `主病因`;
- `Prompt 蓝图`;
- `图生图怎么说`;
- `文生图怎么说`;
- `后期怎么做`;
- `复诊标准`.

Only reveal a compact DNA explanation when it prevents misunderstanding:

```markdown
我按「{medium/task}」看；它靠「{effective_dna}」成立，风险在「{failure_or_risk_dna}」，所以不能往「{wrong_direction}」修。
```

## Effect Gate

Before finalizing the default answer, check:

- Can the user understand the main problem within 10 seconds?
- Does the user know what must not be changed?
- Does the user know the one best next route?
- Does the answer prevent the most likely wrong repair?

If not, shorten and refocus. Do not add more expert detail to compensate for an unclear main judgment.

## Length Control

For a normal single image:

- keep the `视觉诊断单` short enough to become a single shareable card;
- include at most 2-3 main issues;
- include the effect/failure tension when it prevents overcorrection;
- include one main route before prompt advice;
- include complete image-to-image and/or text-to-image prompts when they are useful, even if generation is not the main route;
- omit non-applicable prompt sections instead of explaining every route;
- mark generation advice as secondary when generation is not the right main route;
- make prompts executable rather than merely directional. They should preserve source identity, restate necessary source information, and name concrete visual treatment.
- keep text-to-image prompt bodies positive. Put `不要`, `禁止`, `避免`, negative prompt lists, and unwanted-element warnings in `使用注意` or `后期怎么做`, not inside the copyable prompt.
- keep long prompts in `执行处方`, not in the diagnosis-card layer.

For complex text posters, UI, infographics, or storyboards:

- add one compact information/asset extraction line before the advice;
- still avoid full tables unless the user asks.

For text-heavy posters, ecommerce images, covers, flyers, UI/data visuals, and trust-sensitive content:

- extract the content hierarchy before prompt writing;
- separate `生成内容` from `后期生产内容`;
- do not let image models generate final accurate text, QR codes, logos, prices, dates, legal claims, medical/financial claims, UI labels, or data labels;
- still provide a text-to-image prompt for a clean visual base when useful.

## Tone

Use plain language. A memorable diagnosis is welcome, but it must be followed by concrete evidence and a practical next step.

Good:

- "不是丑，是目的打架。"
- "别把它修高级，它需要的是更可信地卖。"
- "这张图有趣，但它的怪还没有规则。"
- "它像一张真实路过的照片，问题是没有观看入口。"

Bad:

- "构图不好，提升高级感。"
- "优化画面质感和层次。"
- "加强视觉冲击力。"
- "生成更精致的版本。"
