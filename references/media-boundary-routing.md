# Media Boundary Routing

Use this before writing prompt advice. The skill serves AI image users, but not every image problem is an image-generation problem.

The purpose of this reference is to prevent the skill from becoming a universal prompt machine.

## Core Principle

First decide what medium or workflow can actually fix the main disease.

Ask:

- Can an image model solve this without inventing facts, text, data, identity, or layout?
- Does the fix require exact readable information?
- Does the fix require user/product/person identity preservation?
- Does the fix require interface logic or data truth?
- Does the fix require strategy, positioning, or references before visual generation?

If the answer is yes to any non-generation requirement, route accordingly before giving prompt advice.

## Route Types

### 1. Image-To-Image Main Route

Use when:

- source composition and identity should be preserved;
- the issue is local or bounded;
- visual mood, roughness, style DNA, or identity matters;
- exact text/data is not the main problem.

Best for:

- portraits that need light realism repair;
- product images with clear product but weak material/light;
- casual photos needing crop/focus/light repair;
- collage or handmade images where original texture matters;
- scenes with valuable composition but local flaws.

Must include:

- aspect ratio lock;
- identity/category/style DNA lock;
- scoped repair;
- drift prohibition.

### 2. Text-To-Image Main Route

Use when:

- the source direction is useful but must be rebuilt;
- exact source identity is not required or can be reconstructed;
- the original's core assets, style DNA, and composition can be described in words;
- the output is a concept, key visual, story scene, fictional character, or same-origin alternative.

Best for:

- fictional character/poster rebuilds;
- concept art with overloaded effects;
- brand/mood visuals when exact text and data are not needed;
- same-origin exploration after the intent is clear.

Avoid when:

- preserving a real person's identity;
- preserving exact product shape/material;
- preserving exact layout or readable text;
- facts, data, QR codes, UI copy, or legal claims are central.

### 3. Manual Design / Layout Main Route

Use when:

- final typography must be readable and accurate;
- QR codes, logos, dates, prices, contact info, legal text, UI copy, data labels, or factual claims matter;
- the problem is information hierarchy, not visual atmosphere.

Best for:

- text-heavy posters;
- course/event/recruitment/menu graphics;
- ecommerce price and offer layouts;
- UI screenshots;
- infographics and reports.

Generation may help:

- background/key visual;
- product or scene asset;
- style reference;
- text-safe composition.

Generation must not:

- produce final QR code;
- invent final legal/factual text;
- fake data or interface states.

### 4. Split Assets Main Route

Use when:

- one image tries to be multiple assets at once;
- hero visual, feature list, proof, CTA, and brand story compete;
- dense text, screenshots, product, badges, and mood all fight in one frame.

Best for:

- overloaded commercial posters;
- product explainers trying to be ads;
- landing hero visuals with feature list and UI proof;
- course/event graphics with too many messages.

Output should say:

- what separate assets are needed;
- which information belongs to which asset;
- which visual should remain the lead.

### 5. Collect References / Clarify Intent Main Route

Use when:

- the image has many symbols but no clear theme;
- the user goal is unknown and repair direction would change;
- the style benchmark is too vague;
- the image is not obviously bad, just directionless.

Best for:

- abstract campaign visuals;
- music/podcast/event key visuals with unclear theme;
- mood boards with no target use;
- personal/experimental images where the intended reading is unknown.

Output should say:

- what is unclear;
- what one question or reference would unlock the repair;
- give 1-2 possible directions, not a forced prompt.

### 6. Do Not Continue Generating Main Route

Use when:

- generation would hide a truth, compliance, identity, or strategy problem;
- the image implies facts or outcomes that are not established;
- trust-sensitive content lacks responsibility chain;
- the product, person, or claim is misleading.

Best for:

- medical, financial, legal, safety, public welfare, charity, children-related claims;
- fake certificates, fake dashboards, fake proof, fake testimonials;
- real-identity or privacy-sensitive material;
- misleading product features.

Output should say:

- what must be verified or decided first;
- what visual work can resume after verification;
- what must not be generated.

## Hard Routing Rules

Use these as hard defaults unless the user gives context that changes the goal.

### Text / QR / Exact Copy

If the image depends on exact readable text, QR codes, dates, prices, contact info, legal claims, UI copy, data labels, or brand logos:

- main route: manual design/layout;
- generation route: background/key visual/text-safe asset only.

### UI / SaaS / Dashboard

If the image is an interface, SaaS dashboard, app screen, chart, or UI explainer:

- main route: information architecture and interaction/data logic;
- generation route: style reference or illustration support only.

Check:

- task;
- user action;
- component role;
- data meaning;
- navigation;
- state;
- empty/error/loading cases when relevant.

### Infographic / Data Report

If the image implies data or a report:

- main route: data/source/chart structure;
- generation route: visual style only after data is real.

Check:

- source;
- metric definition;
- chart type;
- scale;
- labels;
- comparison logic.

### Trust-Sensitive

If the image involves medical, finance, public welfare, charity, children, safety, legal-adjacent content, evidence screenshots, or real identity:

- main route: facts, responsibility chain, caution, and verification;
- generation route: only after facts are clear, and never for fake proof.

### Real Person / Avatar / ID-Like

If the image is a real or identity-like person:

- main route: image-to-image light repair with identity lock;
- avoid text-to-image as main route.

### Exact Product / Ecommerce

If exact product truth matters:

- main route: preserve product category, material, scale, included components, and real feature boundaries;
- generation route: image-to-image when product is already visible; text-to-image only for concept or non-exact product visuals.

### Collage / Handmade / Meme / Personal Record

If roughness, mismatch, or ordinary realism is the value:

- main route: preserve source charm and locally clarify;
- avoid style unification unless the roughness blocks understanding.

## Route Output Contract

Default output should name:

- main route;
- why this route treats the disease;
- optional secondary route, if useful;
- route to avoid.

Do not list all possible routes equally.

Example:

```text
主路径：后期排版。病因是信息层级和真实文字，不是画面风格。图生图只适合先生成干净底图；不要让模型直接生成最终小字和二维码。
```
