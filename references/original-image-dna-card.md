# Original Image DNA Card

Use this reference as an internal pre-diagnosis and pre-prompt mechanism.

The DNA card is not a default user-facing table. It is the hidden source map that keeps diagnosis, route choice, prompts, and repair verification from drifting away from the uploaded image.

## Core Rule

Before critique or prompt writing, build an internal DNA card.

Do not expose the full card by default. Map it into:

- `先别动`;
- `保留 / 去掉`;
- `Prompt 蓝图`;
- `图生图 Prompt`;
- `文生图 Prompt`;
- `后期处理`;
- `使用注意 / 漂移风险`;
- `复诊标准`.

If the user asks how the diagnosis was made, reveal only the relevant DNA parts.

## DNA Dimensions

### 1. Task DNA

What the image exists to do.

Examples:

- sell;
- explain;
- record;
- express;
- tell a story;
- establish trust;
- create a memory point;
- create atmosphere;
- support a platform cover;
- act as a concept reference.

Why it matters:

- This determines the success mechanism.
- A beautiful image can still fail its task.

### 2. Subject DNA

Who or what must remain recognizable.

Extract:

- person, face, body, age signal, expression, pose;
- product category, shape, material, scale, package, included components;
- character role, silhouette, costume, prop, faction, era, ability;
- IP/mascot identity;
- UI/data object;
- place or environment identity.

Why it matters:

- This defines identity/product/story locks.
- If changed, the image may become a different image.

### 3. Relationship DNA

How subjects, supporting elements, text, background, and props relate.

Extract:

- who looks at or acts on what;
- product-to-benefit relationship;
- character-to-environment relationship;
- text-to-subject hierarchy;
- foreground/background causality;
- mascot/product/brand relationship;
- UI/data/task relationship.

Why it matters:

- Many images fail because relationships are unclear, not because elements are missing.

### 4. Composition DNA

The visual skeleton.

Extract:

- aspect ratio and orientation;
- crop intent;
- camera distance and angle;
- first-read element;
- second-read element;
- foreground/midground/background;
- visual weight and empty space;
- edge pressure;
- platform crop risk;
- text-safe or information zones.

Why it matters:

- Text-to-image needs this to rebuild the source.
- Image-to-image needs this to avoid full layout drift.

### 5. Reading DNA

How the viewer reads the image.

Extract:

- first attention;
- second information layer;
- support/proof layer;
- action/CTA layer;
- final detail or restriction layer;
- where reading gets blocked or competes.

Why it matters:

- Posters, covers, UI, infographics, ecommerce, and social images often fail through reading order.

### 6. Style DNA

What visual temperament the image currently has and what signals create it.

Extract:

- low-price promo;
- cinematic sci-fi;
- restrained fashion;
- cute maternal/baby;
- handmade sketch;
- collage/meme;
- casual snapshot;
- premium minimal;
- retro report;
- game/UI visual;
- documentary realism.

Name the visible signals:

- color;
- type treatment;
- lighting;
- material;
- texture;
- lens;
- line quality;
- decoration density;
- render style;
- production medium.

Why it matters:

- Style should be calibrated, not blindly replaced.

### 7. Emotion DNA

What the image makes the viewer feel or should make them feel.

Examples:

- urgent;
- warm;
- calm;
- playful;
- tense;
- lonely;
- trustworthy;
- intimate;
- absurd;
- premium;
- energetic;
- safe.

Why it matters:

- Emotion can be a core asset even when details change.

### 8. Medium DNA

What kind of produced artifact the image resembles.

Examples:

- street promo poster;
- ecommerce listing;
- editorial fashion street shot;
- game concept art;
- cinematic keyframe;
- app screenshot;
- infographic/report;
- handmade zine;
- family snapshot;
- brand campaign key visual;
- social activity poster.

Why it matters:

- Medium controls what "better" means.
- Do not repair a street promo poster as if it were a luxury campaign unless the user's stated use requires it.

### 9. Useful Imperfection DNA

Which imperfections are part of the image's value.

Examples:

- cheap urgency;
- handmade roughness;
- casual realism;
- meme weirdness;
- childlike softness;
- low-fi collage;
- diary-like messiness;
- aggressive sales energy;
- analog grain.

Why it matters:

- These should not be erased by generic polish.

### 10. Risk DNA

Which elements are dangerous to let the image model invent, alter, or finalize.

Examples:

- face identity;
- product structure;
- packaging text;
- price;
- QR code;
- date;
- metrics/data;
- medical/financial/legal claims;
- UI copy;
- brand logo;
- child/baby product claims;
- certificates/badges;
- event rules.

Why it matters:

- Risk assets determine manual-production boundaries and drift-risk notes.

## How DNA Feeds Outputs

### Feeds `先别动`

Use:

- subject DNA;
- relationship DNA;
- style DNA;
- useful imperfection DNA;
- task DNA.

### Feeds `保留 / 去掉`

Use:

- effective signal from style/emotion/medium/useful imperfection;
- failure signal from relationship/reading/risk/medium mismatch.

### Feeds `Prompt 蓝图`

Use:

- task DNA for output target;
- subject DNA for locks;
- relationship DNA for interactions;
- composition DNA for skeleton;
- reading DNA for hierarchy;
- style/emotion/medium DNA for visual temperament;
- risk DNA for manual boundaries;
- useful imperfection DNA for overcorrection prevention.

### Feeds `图生图 Prompt`

Use:

- high/medium/low fidelity decision;
- source locks;
- local repair areas;
- drift risks;
- risk DNA and manual boundaries.

Image-to-image can rely on the source image, so it does not need to restate every detail. It must state what to preserve, where to edit, how strong the edit should be, and what not to let the model change.

### Feeds `文生图 Prompt`

Use:

- task DNA;
- composition DNA;
- subject DNA;
- relationship DNA;
- reading DNA;
- style/emotion/medium DNA;
- useful imperfection DNA;
- risk DNA.

Text-to-image cannot see the source, so it must reconstruct the necessary source information and visual skeleton. If the image contains text, product labels, claims, UI, or data, describe the information hierarchy and content assets even when final accurate production must happen manually.

Text-to-image prompt bodies should use positive target-state language. Do not place risk words, negative prompts, `不要`, `禁止`, `避免`, or unwanted-element lists inside the copyable prompt body. Translate risk DNA into safe visual structures such as placeholder panels, clean information zones, verified manual text areas, stable subject relationships, and believable materials. Put drift risks in `使用注意` or `后期处理`.

### Feeds `后期处理`

Use:

- risk DNA;
- reading DNA;
- content/claim fate.

### Feeds `复诊标准`

Use:

- task DNA;
- subject DNA;
- effective/failure tension;
- main disease;
- risk DNA.

## Text And Information DNA

When text appears, extract:

- exact visible major text when readable;
- likely meaning when text is distorted;
- title / subtitle / proof / support / CTA / restriction;
- whether text is core, supporting, noise, risk, or optional;
- whether each claim should preserve meaning, rewrite, verify, manually produce, or delete;
- approximate reading layer, not exact pixel position.

For text-to-image prompts:

- state the actual content hierarchy;
- say which exact text should appear only if the model supports reliable text;
- otherwise ask for text-safe placeholders and provide a separate manual production list.

Do not hide text content from the prompt blueprint just because final text should be added manually. The model still needs to understand what the layout is for.

## DNA Quality Check

A DNA card is weak if:

- it names a category but not visible evidence;
- it lists objects but not relationships;
- it identifies style but not medium;
- it preserves every visible element equally;
- it misses reading order;
- it misses useful imperfections;
- it misses risk assets;
- it cannot explain what would make a prettier version wrong.

## Public Disclosure Rule

Default:

- do not show the full DNA card.

Show a compact piece when:

- it explains a surprising route;
- it prevents overcorrection;
- the user asks how the diagnosis was made;
- the image has multiple plausible uses.

Example:

```text
我按「社媒活动海报」看；它现在靠小羊 IP 和紫粉音乐氛围成立，但风险在母婴产品信息和活动规则不够可信，所以不能只往更可爱修。
```
