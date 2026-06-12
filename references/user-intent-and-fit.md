# User Intent and Fit

Use this reference when the user gives a purpose, platform, audience, format, or desired use. The user's stated use is the primary diagnosis frame, but it is not always automatically correct for the uploaded image.

The skill should respect the user's intent and still diagnose whether the current image can serve that intent.

## Core Rule

When the user states a use, diagnose in this order:

1. User-stated use
2. Visible image job
3. Fit or mismatch between the two
4. Prescription for the stated use

Do not ignore the user's stated use because the image resembles another category. Also do not blindly accept the stated use if the image would fail in that context.

## Fit Check

Internally ask:

- What does the user say this image is for?
- What does the image currently look like it is for?
- Are these aligned, partially aligned, or mismatched?
- If mismatched, is the image close enough to adapt, or should the user split/rebuild it?
- Which diagnosis would change if the use changes?

## Fit States

### Aligned

The visible image job matches the user's stated use.

Example:

- user says "ecommerce poster";
- image has product, price, claims, CTA, and sales layout.

Prescription:

- diagnose directly against that use;
- do not spend time explaining other possible uses unless helpful.

### Partially Aligned

The image has some useful assets for the user's purpose but is not yet built for that purpose.

Example:

- user says "Xiaohongshu cover";
- image has a strong portrait but no title hook or thumbnail hierarchy.

Prescription:

- preserve the useful assets;
- name what is missing for the stated use;
- give a route that adapts the image rather than fully reclassifying it.

### Mismatched

The image mainly serves a different purpose than the user stated.

Example:

- user says "brand hero";
- image behaves like a dense promotional flyer.

Prescription:

- say the mismatch clearly;
- diagnose what must change for the stated use;
- recommend split/rebuild if the current assets fight the requested purpose.

### Unclear

The user does not state a use and the image supports multiple plausible uses.

Prescription:

- make one working assumption;
- mention 1-2 alternate use branches only if the repair would substantially differ;
- avoid asking the user to choose unless the next step would be risky or wasteful.

## Purpose-Specific Checks

Use these as examples, not limits.

- `ecommerce main image`: product truth, scale, material, included components, background cleanliness, platform crop.
- `ecommerce promo poster`: offer clarity, product proof, price/CTA hierarchy, trust, manual text production.
- `social cover`: thumbnail first-read, title hook, platform crop, face/subject memory, emotional click reason.
- `brand key visual`: memory point, brand/product specificity, extensibility, copy-safe area.
- `story/keyframe`: action beat, character relationship, camera intention, scene causality.
- `avatar/profile`: identity preservation, face geometry, crop, expression, recognizability.
- `UI/product screen`: task logic, data/component credibility, state, interaction meaning.
- `infographic/report`: source, metric, chart type, scale, takeaway, data truth.
- `personal record/photo`: moment, place, relationship, viewing entry, authenticity.
- `poster/event/course`: title, promise, proof, time/place/price/CTA, production typography.
- `trust-sensitive`: source, responsibility, claim boundaries, restraint, proof.

## Output Consequence

If the user's stated use and the visible image job differ, include a compact line:

```text
我按你说的「{stated_use}」来诊断；但这张图现在更像「{visible_job}」，所以主问题是{fit_gap}.
```

If aligned, keep the fit check hidden and proceed.

## Prompt Consequence

Prompts must serve the stated use, not only the current image category.

For example:

- A portrait used as a social cover needs title-safe space and first-read hook.
- A product render used as ecommerce needs material/scale truth and manual production text.
- A cinematic frame used as poster needs key art structure and text-safe area.

When the image is mismatched, the prompt should say whether it is adapting, rebuilding, or generating an asset for later layout.
