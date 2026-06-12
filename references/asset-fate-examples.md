# Asset Fate Examples

Use these examples to decide what must be preserved, what can be reorganized, what can be removed, and what should be handled carefully. These are examples, not fixed categories.

## Universal Fate Types

Visual assets:

- `Core`: must remain recognizable or the image becomes a different image.
- `Supporting`: should usually remain but can be regrouped, simplified, clarified, or reduced.
- `Noise`: weakens the image and can be removed, merged, or omitted from text-to-image prompts.
- `Risk`: may be false, unsafe, misleading, identity-changing, or production-inaccurate; verify, rewrite, handle manually, or delete.
- `Optional`: can stay or go depending on the user's stated use, platform, and output target.

Content / claim assets:

- `Preserve meaning`: central and likely safe, but wording or placement may improve.
- `Rewrite to reduce risk`: useful but exaggerated, absolute, misleading, platform-risky, or trust-damaging.
- `Verify then keep`: factual claim, metric, material, ingredient, performance, certification, date, organization, price, award, or product specification.
- `Manual production`: exact typography, QR code, logo, legal text, UI copy, packaging copy, data labels, disclaimers, date, price, or regulated claim.
- `Delete`: decorative, redundant, fake-looking, unverifiable, harmful to trust, or unrelated to the chosen use.

Asset fate depends on use. A decorative mascot may be core for a campaign activity, supporting for a product poster, and noise for an ecommerce main image.

Do not preserve every visible detail in a text-to-image prompt. Preserve the source's job, identity, and effective signal; omit noise that would recreate the same failure.

## Product Poster

Core assets:

- product identity, shape, angle, and category;
- product name or offer;
- price, key benefit, key claim, or CTA when they define the poster;
- brand or shop identity when visible and relevant.

Supporting assets:

- background color system;
- promo labels, icons, use-scene hints;
- decorative urgency cues.

Noise assets:

- repeated badges;
- excessive outlines and stickers;
- decorative elements that compete with the product or price.

Risk assets:

- fake QR code;
- fake legal text;
- exaggerated "best/lowest/guaranteed" claims;
- AI-generated small text;
- misleading feature promises.

Content / claim fate:

- product name and offer: preserve meaning, verify when factual;
- price and discount: verify then keep, manual production;
- "lowest", "official", "guaranteed", "best": rewrite to reduce risk or verify;
- QR code and shop info: manual production;
- product material/performance claims: verify then keep;
- repeated urgency slogans: rewrite or delete.

Repair direction:

- preserve product, offer, and action path;
- repair hierarchy and trust;
- do not premium-wash low-price commerce by default.

## Film Frame / Storyboard

Core assets:

- characters and their relationship;
- action beat;
- scene location;
- camera intention: distance, angle, point of view, tension, or reveal;
- story information that must remain clear.

Supporting assets:

- lighting mood;
- props that explain place or era;
- background depth;
- costume and set details.

Noise assets:

- random props that steal attention;
- unclear extra characters;
- AI artifacts that do not serve the scene.

Risk assets:

- character identity drift;
- changed era or genre;
- changed relationship between characters;
- impossible body or action logic.

Optional assets:

- extra props that do not affect the story beat;
- secondary atmosphere effects;
- background details that can change if the camera intention improves.

Repair direction:

- preserve scene and character relationship first;
- optimize atmosphere, light, framing, and focus only if they clarify the story beat.

## Collage / Surreal / Meme

Core assets:

- absurd premise or joke;
- key contradictory elements;
- collage material quality, cut edges, found-object mismatch, or low-fi source logic;
- the element combination that makes the image memorable.

Supporting assets:

- background texture;
- secondary objects that reinforce the premise;
- rough edges, paper grain, scan marks, annotation marks.

Noise assets:

- random objects that do not participate in the premise;
- edge clutter;
- repeated weirdness with no new meaning.

Risk assets:

- over-unifying style, lighting, or perspective;
- making the image too realistic;
- removing the handmade/cut-out evidence;
- adding generic surreal symbols.

Optional assets:

- secondary strange objects that are funny but not essential;
- texture marks that can vary while preserving handmade/collage evidence.

Repair direction:

- simplify only the elements that do not serve the premise;
- keep weirdness, but clarify its internal rule.

## Casual Photo / Life Record

Core assets:

- real moment, person, place, activity, or memory point;
- ordinary realism;
- identity and relationship if people appear;
- location or time-of-day feeling when it matters.

Supporting assets:

- background context;
- lived-in objects;
- casual imperfections;
- natural light and color.

Noise assets:

- accidental clutter at the edges;
- blur or exposure issues that block understanding;
- distracting objects unrelated to the moment.

Risk assets:

- turning the photo into an ad;
- changing a person's identity;
- over-smoothing skin or texture;
- making the scene too staged.

Optional assets:

- minor background objects;
- color treatment;
- crop edges, as long as the memory point and relationship survive.

Repair direction:

- preserve ordinary realism;
- repair focus, crop, exposure, and clutter only as needed.

## Portrait / Avatar / Character

Core assets:

- face identity, silhouette, hairline, body proportion;
- expression and emotional beat;
- clothing/costume logic;
- key prop, faction, era, world setting, or role.

Supporting assets:

- background mood;
- pose clarity;
- lighting and material detail.

Noise assets:

- generic glow;
- unrelated symbols;
- background effects that compete with identity.

Risk assets:

- changing the person;
- generic beauty upgrade;
- hands, eyes, teeth, jewelry, costume, or prop errors;
- age, ethnicity, role, faction, or era drift.

Optional assets:

- background effects;
- secondary accessories;
- generic style flourishes that do not define identity.

Repair direction:

- preserve identity before beauty;
- make the character clearer, not different.

## UI / Dashboard / Infographic

Core assets:

- information structure;
- key data relationship;
- user task or workflow;
- primary chart, table, step, or decision path.

Supporting assets:

- visual system;
- icons, labels, grouping containers;
- supporting charts or annotations.

Noise assets:

- decorative widgets;
- meaningless graphs;
- tiny fake UI text;
- redundant panels.

Risk assets:

- fake data used as proof;
- misleading scale;
- impossible interface behavior;
- unreadable labels;
- privacy-sensitive or regulated claims.

Content / claim fate:

- data labels and metrics: verify then keep, manual production;
- UI labels and copy: manual production;
- fake numbers: delete or replace with real data;
- decorative charts: delete or redesign as actual information.

Repair direction:

- preserve information logic and task flow;
- simplify decoration;
- do not treat fake dashboard texture as real proof.

## Text-Heavy Poster / Course / Event

Core assets:

- title;
- offer, event, course, time, place, price, or CTA;
- audience promise;
- organizer or brand when relevant.

Supporting assets:

- subtitle;
- benefit list;
- speaker or product image;
- platform/crop context.

Noise assets:

- repeated slogans;
- over-styled badges;
- background texture that hurts reading.

Risk assets:

- fake QR code;
- fake dates, prices, claims, legal text;
- AI-generated final typography;
- unreadable small text.

Content / claim fate:

- title, event/course/product identity, CTA: preserve meaning;
- time, place, date, price, organizer, legal text: verify then keep, manual production;
- slogans and benefit phrasing: preserve meaning or rewrite to reduce risk;
- repeated badges and fake proof: delete or rewrite;
- exact final typography: manual production.

Repair direction:

- extract information hierarchy before critique;
- use AI for clean visual base and text-safe areas;
- add final production text manually when accuracy matters.
