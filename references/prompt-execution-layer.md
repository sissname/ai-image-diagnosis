# Prompt Execution Layer

Use this reference when turning diagnosis into image-to-image or text-to-image advice for AI image users.

The prompt should not behave like a pixel-precise layout command. Image models often ignore exact percentages, coordinates, and overly mechanical instructions. Prefer priority, visual relationships, composition zones, style DNA, and concrete visual treatment.

Do not assume every problem should be solved by a prompt. Route the problem first.

## Route Before Prompt

Before writing image-to-image or text-to-image advice, decide the proper next route:

- `image-to-image`: best when the original is worth preserving and the fix is scoped.
- `text-to-image`: best when the image needs a same-origin rebuild and the source can be reconstructed clearly in words.
- `manual design/layout`: best when final readable text, QR codes, logos, UI copy, charts, legal claims, medical/financial claims, or production typography are required.
- `split assets`: best when one image is trying to do too many jobs.
- `collect references`: best when the user goal, visual benchmark, or quality bar is too vague.
- `do not continue generating`: best when generation would hide a strategy, truthfulness, compliance, or identity problem.

Prompt advice is useful only after the route is chosen. If generation is secondary, say that clearly.

When generation can help, provide a complete executable prompt, not only a direction. A user should be able to copy the prompt into an image tool and understand what result it is meant to produce.

For routes where final production cannot be generated safely or accurately, still provide a bounded generation prompt when useful:

- text-heavy poster: generate a text-safe visual base, not final typography;
- ecommerce poster: generate or repair product/background visual, not final price, QR code, legal claim, or brand mark;
- UI/data: generate a visual style mock or background asset only, not final interface/data proof;
- trust-sensitive: generate only after facts are verified, and do not generate fake proof, certificates, endorsements, QR codes, or claims.

## Core Rule

Professional diagnosis must be translated into model-readable visual language.

Do not stop at:

- improve hierarchy;
- make it more premium;
- clean the layout;
- strengthen trust;
- keep the style.

Translate into:

- what the viewer should notice first, second, and third;
- where attention should roughly gather;
- how subjects, text areas, props, background, and empty space relate;
- what visual temperament must remain;
- what concrete changes should happen without changing the source identity.

Before writing any prompt, extract the source assets that the prompt must respect.

For text-heavy or information-heavy images, extract at minimum:

- main title;
- key offer, fact, or promise;
- support/proof points;
- target audience or use scene;
- action path or CTA;
- restriction, date, price, legal claim, QR code, logo, or other manual-production asset;
- original visual temperament and why it should or should not be preserved.

For non-text images, extract at minimum:

- primary subject and identity anchors;
- supporting elements and relationships;
- setting, background, or story situation;
- aspect ratio and crop intent;
- style DNA and source value;
- risk assets that must not be invented or changed.

Also extract the effect/failure tension:

- effective signal to preserve;
- failure signal to reduce;
- overcorrection risk if the prompt makes the image too clean, too premium, too cute, too cinematic, too commercial, too realistic, too coherent, or too generic.

## Why Not Over-Precise Instructions

Avoid relying on:

- exact percentages such as "product occupies 45%";
- exact coordinates such as "place at x=120, y=80";
- long lists of tiny layout positions;
- contradictory instructions such as "keep the original composition" and "move every element";
- negative-only prompts.

Use instead:

- relative scale: large primary subject, secondary supporting labels, small footer details;
- composition zones: upper title area, central product area, lower action area;
- reading order: title first, product second, price/action third;
- spacing behavior: clearer breathing room around the product, grouped labels, less edge crowding;
- preservation priority: describe the source subject, aspect ratio, main composition, and style DNA as stable target-state features.

## Image-to-Image Advice

Because the model sees the original image, the prompt should be conservative and anchored.

Use image-to-image only when:

- the original composition, identity, or mood should survive;
- the problem is local or bounded;
- preserving the source matters more than exploring a new direction.

Do not use image-to-image as the main route when:

- the image's strategy or information architecture is broken;
- the product, person, character, or claim is misleading;
- readable text or exact UI/data must be repaired;
- the original prompt needs a same-origin rebuild rather than local repair.

Include:

1. Source lock
   - preserve aspect ratio and crop intent;
   - preserve main subject identity, position, relative scale, and silhouette;
   - preserve composition relationships and style DNA;
   - preserve any useful roughness, cheap urgency, handmade marks, casual realism, or absurd premise.

2. Repair scope
   - name only the problems to repair;
   - describe the visible treatment, not abstract quality words;
   - keep edits local unless the repair path is `重做`.

3. Drift control
   - name identity, style, layout, text, QR, product, and genre risks as usage notes when relevant.

4. Edit strength
   - light: clarity, crop, focus, clutter, contrast, local material;
   - medium: hierarchy, background simplification, text-safe area, product trust;
   - heavy: only when the current strategy is broken, and state what may change.

Image-to-image prompt shape:

```text
基于原图进行{轻度/中度/重度}调整。保留原图{比例、主体、主体位置、构图关系、风格 DNA、重要信息/情绪}。

原图必须保留：{core assets and content assets}.

只调整：{specific visible repairs}.

表现方式：{how the repair should look visually, using relative hierarchy and relationships}.

后期边界：{manual-production assets or unsafe/inaccurate assets}.

使用注意：{specific drift risks}.
```

## Text-to-Image Advice

Because the model cannot see the original image, the prompt must reconstruct the source before improving it.

Use text-to-image only when:

- a same-origin rebuild is useful;
- the original's core assets and style DNA can be described clearly;
- the output can tolerate reconstruction rather than exact preservation.

Do not use text-to-image as the main route when:

- the user's goal is to preserve a specific person, product, exact layout, exact text, QR code, or evidence;
- the source's value comes from hard-to-describe material details that are better preserved through image-to-image;
- the problem is actually copy, legal, data, or production layout.

Include:

1. Image job and aspect ratio
   - poster, product image, casual photo, collage, UI visual, avatar, story poster, etc.;
   - intended use when inferable;
   - original aspect ratio or nearest supported ratio.

2. Source content
   - primary subject;
   - supporting objects or characters;
   - background and setting;
   - text/information assets when relevant;
   - spatial relationships and rough composition.

3. Visual DNA
   - low-price promo, handmade zine, casual snapshot, absurd collage, documentary realism, premium restraint, retro print, UI cleanliness, etc.;
   - name what should stay imperfect if imperfection is the charm.

4. Improvement target
   - what should become clearer, more trustworthy, more legible, more focused, more coherent, or more emotionally specific;
   - describe visible mechanisms, not only abstract adjectives.

5. Text and production boundary
   - for text-heavy images, ask for text-safe areas, placeholder panels, or no real text;
   - final typography, QR code, logo, legal text, UI data, and exact claims should be added later when production accuracy matters.

6. Positive drift control
   - keep subject category, identity, style temperament, core composition, and useful roughness as affirmative target-state descriptions;
   - describe risk assets as placeholders, safe zones, verified manual text areas, neutral UI/data structures, or manually finished production layers.

Text-to-image prompt shape:

```text
{aspect ratio} {image type}，用途是{job}。

画面需要重建原图的核心设定：{source content and spatial relationships}.

必须保留的信息资产：{title/offer/proof/audience/CTA/date/price/etc when relevant}.

视觉气质：{style DNA and do-not-erase value}.

优化方向：{visible improvement mechanisms}.

文字/信息处理：{text-safe areas, placeholder blocks, or manual design boundary}.
```

Place `漂移风险 / 使用注意` outside the copyable text-to-image prompt. Do not put `不要`, `禁止`, `避免`, negative prompt lists, or unwanted objects inside the text-to-image prompt body.

## Executable Prompt Requirements

A prompt is not complete if it only says what to improve. It must define:

1. Output target
   - final repaired image, text-safe base image, product/background image, style reference, or concept rebuild.

2. Source preservation
   - aspect ratio or nearest supported ratio;
   - subject identity;
   - content assets;
   - visual temperament;
   - effective signal that must survive;
   - composition or reading-order relationship.

3. Specific visual operations
   - what becomes clearer;
   - what becomes quieter;
   - which failure signal is reduced;
   - what is grouped, separated, simplified, sharpened, lit, cropped, or made more believable.

4. Manual-production boundary
   - which exact text, QR code, logo, data, price, date, legal claim, UI copy, or regulated statement must be added outside the image model.

5. Drift-risk notes
   - what the model is likely to change, invent, beautify, premium-wash, commercialize, simplify away, overclean, or normalize;
   - for text-to-image, translate those risks into positive target-state wording inside the prompt and put the risk note outside the prompt.

For text-to-image, the prompt must be complete enough that a model that never saw the source can reconstruct the necessary original information and improve it without making a different image.

For image-to-image, the prompt may rely on the source image visually, but it must still state the source locks and change boundary.

## Describe From These Aspects

When a prompt must be complete, cover the relevant aspects below:

- aspect ratio and crop intent;
- image type and intended job;
- primary subject and identity lock;
- supporting elements and their relationship to the subject;
- foreground, midground, background, and depth;
- composition zones and reading order;
- visual hierarchy and attention priority;
- style DNA and temperament;
- material, texture, light, perspective, and contact shadows;
- emotional tone or story premise;
- text/information hierarchy and manual-production boundaries;
- edit strength and allowed change range;
- drift risks and common model failure modes, expressed as notes outside text-to-image prompt bodies;
-復诊标准: how to tell whether the next version preserved the source while improving the problem.

## Good Prompt Test

A good repair prompt should pass these checks:

- If used for image-to-image, it should not need to fully re-describe the whole image, but it must lock the source identity and scope the repair.
- If used for text-to-image, someone who never saw the source should still know what must be preserved.
- It should explain what to generate, not only what to avoid or what to improve.
- If used for text-to-image, its copyable prompt body should be positive. Negative wording belongs in usage notes, not in the prompt itself.
- It should define whether the output is a final image, a visual base, or an asset for later layout.
- It should make the image more useful without turning it into a different image.
- It should protect the source's reason for existing.
