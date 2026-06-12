# Logic Validation Checklist

Use this checklist when testing whether the skill's underlying logic is strong enough. This is for development and evaluation, not normal user output.

## 1. Real Understanding Check

Pass if the diagnosis can cite visible evidence and relationships.

Questions:

- What exact visual/text elements support the inferred image type?
- What is the intended first, second, and third read?
- What visible relationship creates the current value?
- What visible relationship creates the current failure?
- What would collapse if a certain element were removed or changed?

Failure signs:

- diagnosis uses broad labels without evidence;
- it says "AI feel" without naming why;
- it identifies a style but not the specific visible traits;
- it misses a key subject, text layer, or relationship.

## 2. Original DNA Check

Pass if the diagnosis builds a useful internal source map before critique or prompt writing.

Questions:

- What is the task DNA?
- What is the subject DNA?
- What is the relationship DNA?
- What is the composition skeleton?
- What is the reading order?
- What visible signals create style, emotion, and medium?
- Which imperfections are useful?
- Which risk assets must not be invented, altered, or finalized by the image model?

Failure signs:

- lists objects but not relationships;
- names style without visual signals;
- misses reading order in text-heavy/UI/data images;
- treats all imperfections as flaws;
- misses product/person/claim/data/QR/text risk;
- text-to-image prompt cannot reconstruct the original without seeing it.

## 3. User Intent Fit Check

Pass if the diagnosis respects the user's stated use while checking whether the image actually fits that use.

Questions:

- Did the user state a purpose, platform, audience, or format?
- What does the image visibly look like it is for?
- Are the stated use and visible job aligned, partially aligned, mismatched, or unclear?
- If mismatched, does the diagnosis name what must change for the user's use?
- Would the prescription change if the use changed?

Failure signs:

- ignores the user's stated use;
- blindly accepts a stated use even when the image fights it;
- diagnoses only by image category and not by user task;
- asks the user to choose when a reasonable working assumption would work.

## 4. Good Mechanism Check

Pass if the skill states how this kind of image should work when good.

Questions:

- What is the primary success mechanism?
- Is there a secondary mechanism?
- Do the mechanisms conflict?
- Which mechanism should win?

Failure signs:

- only lists flaws;
- assumes all images should be premium, clean, realistic, or commercial;
- cannot explain what "better" means for this image type.

## 5. Effect / Failure Tension Check

Pass if the diagnosis names what is already effective and what nearby signal makes it fail.

Questions:

- What should survive because it makes the image work?
- What should be reduced because it turns that strength into failure?
- What overcorrection would erase the image's value?

Failure signs:

- only says what is bad;
- repairs the image by normalizing it;
- removes useful cheapness, weirdness, roughness, cuteness, mood, or restraint;
- cannot say what should not be "improved."

## 6. Asset Fate Check

Pass if the skill separates:

- core assets: must preserve;
- supporting assets: keep but can organize;
- noise assets: weaken, merge, or remove;
- risk assets: remove, rewrite, verify, or handle manually.
- optional assets: include or omit depending on use and output target.

For content claims, pass if the skill separates:

- preserve meaning;
- rewrite to reduce risk;
- verify then keep;
- manual production;
- delete.

Failure signs:

- treats every visible object as equally important;
- deletes meaningful roughness, weirdness, or context;
- preserves clutter just because it exists;
- fails to flag fake text, QR codes, UI data, claims, or identity risk.

## 7. Route Check

Pass if the skill chooses the right next route before writing prompt advice.

Routes:

- image-to-image;
- text-to-image;
- manual design/layout;
- split assets;
- collect references;
- do not continue generating.

Failure signs:

- always gives prompts even when the issue is text, data, claim, or layout;
- uses text-to-image when exact identity or layout preservation is needed;
- uses image-to-image when the image strategy is broken;
- fails to recommend manual production for QR codes, typography, UI copy, or legal text.

## 8. Role Conflict Check

Pass if roles create a real decision, not a list.

Questions:

- Which roles matter for this image?
- What do they disagree about?
- Whose advice wins for the inferred goal?
- What is deliberately sacrificed?

Failure signs:

- roles repeat the same advice;
- no conflict is resolved;
- role labels add length but not decisions.

## 9. Prompt Blueprint Check

Pass if complete prompts are based on an internal generative blueprint, not only diagnosis wording.

Questions:

- What is the output target: final image, repair, same-origin rebuild, text-safe base, product/background asset, style reference, or manual-only?
- What is the fidelity level: high, medium, or low/same-origin rebuild?
- What is the composition skeleton?
- Which DNA dimensions feed the prompt?
- What source locks are required?
- What may change?
- What must be handled manually?
- What drift is most likely?
- For text-to-image, how are drift risks translated into positive target-state wording?

Failure signs:

- prompt is a list of advice rather than a generation plan;
- prompt omits aspect ratio/crop intent;
- prompt does not reconstruct source structure for text-to-image;
- prompt ignores relationship, reading, medium, useful imperfection, or risk DNA;
- prompt over-preserves noise or under-locks core assets;
- prompt is so rigid that it fights the model.

## 10. Prompt Quality Check

Pass if prompt advice preserves source value and is route-appropriate.

Image-to-image should:

- lock source ratio, subject, identity, composition, and style DNA;
- scope the repair;
- name forbidden drift.

Text-to-image should:

- reconstruct core assets and style DNA;
- reconstruct relationship, composition, reading, medium, and relevant text/information DNA;
- selectively keep supporting assets;
- omit noise;
- route risk assets to manual production;
- use positive target-state language in the copyable prompt body;
- keep `不要`, `禁止`, `避免`, negative prompt lists, and unwanted-element warnings outside the prompt body;
- avoid exact pixel-like commands.

Failure signs:

- prompt describes a different image;
- prompt only says "improve" without visible mechanisms;
- prompt carries noise as if it were core;
- prompt omits actual title/offer/CTA/specs/claims from the blueprint when text drives the image;
- prompt asks the model to generate exact production text or QR codes.
- text-to-image prompt body names unwanted objects or failure modes instead of describing the desired visual structure.

## 11. Outcome Check

Pass if the user can tell whether the next version is better, not just different.

Questions:

- What must still be recognizably preserved?
- What problem should visibly improve?
- What would count as overcorrection?

Failure signs:

- success standard is "more beautiful" or "more refined";
- no preservation check;
- no warning for common drift.

## 12. Scope / Complexity Check

Pass if the internal diagnosis is complete but the public answer shows only the useful amount.

Questions:

- Did the skill run the full underlying reasoning?
- Did the answer avoid dumping every internal table by default?
- Are complete prompts still available when useful?
- Is the output shaped by the image rather than a rigid template?

Failure signs:

- shallow diagnosis because the answer is short;
- long answer that exposes every internal step;
- same section order and same wording for every image;
- important prompt blueprint information removed for brevity.

## 13. External Delivery Check

Pass if the public answer separates understanding from execution.

Questions:

- Can the `视觉诊断单` stand alone as a compact shareable card?
- Does it include task, diagnosis, preserve/remove tension, main disease, route, misdiagnosis warning, and success standard?
- Is the `执行处方` practical enough to copy, edit, and run?
- Are long prompts kept out of the shareable diagnosis layer?
- Does the output still adapt to the image instead of filling a dead template?

Failure signs:

- diagnosis card is overloaded with full prompts;
- execution prescription is only advice and not runnable;
- every image gets the same fields with the same tone;
- the shareable layer is fun but loses the actual repair path;
- the execution layer is complete but not connected to the diagnosis.
