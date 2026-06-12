# Main Route Templates

Use these when the main route is not simply image-to-image or text-to-image. These templates keep the skill focused on the right prescription.

Do not expose full templates by default. Use them to produce a short, practical answer.

## UI / SaaS Main Route

Use when the image is an app screen, dashboard, SaaS product visual, feature UI, or interface-like graphic.

Main disease usually belongs to:

- task structure;
- component role;
- navigation/state;
- data meaning;
- interaction credibility.

Check:

- What task is the user supposed to complete?
- What is the primary screen state?
- Which component is primary, secondary, decorative, or fake?
- Are buttons, tabs, cards, charts, and navigation doing real work?
- Does the UI imply data or actions that are impossible or unexplained?

Default prescription:

- clarify user task first;
- define module hierarchy;
- remove decorative fake UI;
- make data/components meaningful;
- use image generation only for illustration, mood, or style reference.

Short output pattern:

```text
主路径：界面结构重做。病因不是画风，而是这个界面还没有真实任务逻辑：{visible evidence}. 先确定用户要完成的动作，再整理导航、主模块和按钮状态。生图最多做风格参考，不建议直接生成最终 UI。
```

## Data / Infographic Main Route

Use when the image contains charts, reports, dashboards, metrics, diagrams, comparison graphics, or data-like visuals.

Main disease usually belongs to:

- data source;
- metric definition;
- chart type;
- scale and labels;
- takeaway.

Check:

- What is the data source?
- What metric is being shown?
- Is the chart type suitable?
- Are labels, scale, units, and comparisons readable?
- Is the visual implying precision without evidence?

Default prescription:

- define source and metric;
- choose chart type;
- establish hierarchy and takeaway;
- then style the visual;
- do not generate fake data or fake reports.

Short output pattern:

```text
主路径：数据结构重做。病因不是复古/科技风不够，而是图表没有可信的数据关系：{visible evidence}. 先确定来源、指标、单位和图表类型，再做视觉风格。不要用生图模型伪造最终数据图。
```

## Trust-Sensitive Main Route

Use for medical, finance, charity, public welfare, children, safety, legal-adjacent, evidence, real identity, or claims-heavy content.

Main disease usually belongs to:

- source clarity;
- responsibility chain;
- evidence;
- claim boundaries;
- ethical restraint.

Check:

- Who is responsible?
- What claim is being made?
- What proof is shown?
- What time, place, organization, limitation, or disclaimer is missing?
- Does the visual create pressure, fear, fake authority, or false certainty?

Default prescription:

- verify facts first;
- clarify source/responsibility;
- remove fake proof and vague authority;
- use restrained hierarchy;
- visual generation only after facts are established.

Short output pattern:

```text
主路径：先补事实链。病因不是画面不够温暖/专业，而是可信责任没有立住：{visible evidence}. 先补主体、来源、时间、证明和限制，再做视觉；不要让 AI 生成证书、二维码、机构背书或效果承诺。
```

## Text-Heavy Main Route

Use for posters, course graphics, event pages, menus, recruitment ads, promo flyers, covers, social ads, or any image where text carries the job.

Main disease usually belongs to:

- information hierarchy;
- copy fate;
- readability;
- production typography;
- action path.

Check:

- What is the title?
- What is the key fact/offer?
- What proof or reason supports it?
- What action should the viewer take?
- What restrictions, dates, prices, legal text, or contact info must be accurate?

Copy fate:

- preserve meaning;
- rewrite;
- remove;
- manual production layout.

Default prescription:

- extract information layers;
- decide copy fate;
- create text-safe visual structure;
- add final text, logo, QR code, price, legal claims, and UI copy manually.

Short output pattern:

```text
主路径：信息层级和后期排版。病因不是单纯不好看，而是文字承担了主要任务却没有阅读顺序：{visible evidence}. 先拆主标题、关键利益、证明、行动入口和风险信息；真实文字、价格、日期、二维码后期排版，不交给生图模型。
```

## Product / Ecommerce Main Route

Use when the image is a product photo, product poster, ecommerce listing, packaging visual, catalog image, comparison ad, product demo, or product-led social graphic.

Main disease usually belongs to:

- product recognition;
- material and scale;
- use context;
- offer / selling point;
- trust;
- production separation between image and text.

Check:

- Can the viewer identify what the product is within 2 seconds?
- Are material, size, quantity, package, and key components believable?
- Is the scene showing use, desire, proof, or only decoration?
- Which selling point is visible, and which is only written?
- Are price, specs, claims, QR codes, badges, and legal facts accurate or AI-faked?

Default prescription:

- preserve product identity, shape, material, package, and scale;
- make one selling point visually legible;
- reduce background/style only when it competes with product understanding;
- handle price, specs, claims, logo, QR code, and legal text manually;
- use image-to-image for photo/product truth repair; use text-to-image only when rebuilding a concept scene without needing exact product identity.

Short output pattern:

```text
主路径：商品识别和卖点重排。病因不是单纯不高级，而是用户还不能稳定判断“这是什么、好在哪、可信吗”：{visible evidence}. 先保住产品形状/材质/尺度，再让一个卖点进入画面；价格、规格、Logo、二维码和承诺后期排版，不交给生图模型。
```

## Photo / Record Main Route

Use when the image is a personal photo, travel/landscape photo, food photo, casual record, behind-the-scenes photo, event snapshot, daily-life image, or documentary-feeling image.

Main disease usually belongs to:

- viewing entry;
- light and color cleanliness;
- subject relationship;
- moment selection;
- spatial depth;
- authenticity preservation.

Check:

- What is the viewer supposed to notice first?
- Is the image valuable because it is real, casual, messy, intimate, or accidental?
- Is the problem technical noise or a missing viewing anchor?
- Would making it cinematic, commercial, or overly clean erase its value?
- Is the requested use a memory, social post, product appeal, or visual reference?

Default prescription:

- preserve realness, moment, location cues, and subject relationship;
- repair only the issue that blocks viewing;
- improve light, crop, local distraction, and color discipline without changing the event;
- avoid turning record photos into ad photography unless the user asks for that purpose.

Short output pattern:

```text
主路径：轻修观看入口。病因不是它不够大片，而是观众不知道先看哪里/哪里被脏光或杂物打断：{visible evidence}. 保留真实瞬间和生活感，只修光线、裁切、干扰物和主体关系；不要把它改成商业样片。
```

## Character / Storyboard Main Route

Use when the image is a character design, avatar concept, game/anime/fantasy figure, film still, storyboard, keyframe, narrative scene, comic panel, or worldbuilding image.

Main disease usually belongs to:

- identity lock;
- action relationship;
- silhouette;
- costume / prop logic;
- camera intent;
- scene causality;
- mood consistency.

Check:

- Who is this character or what role do they play?
- What must remain recognizable: face, silhouette, clothing, prop, species, age, ability, posture, relationship?
- What is happening in the scene?
- Where is the camera, and what does the shot want the viewer to feel or understand?
- Are cool details supporting identity/story, or just visual noise?

Default prescription:

- preserve identity anchors, silhouette, role, props, and action relationship;
- simplify or reorganize details that do not support identity/story;
- repair lighting, pose, anatomy, camera, and background to clarify the scene;
- use image-to-image for identity-sensitive repair;
- use text-to-image only when rebuilding the same-origin concept with explicit identity, action, camera, and world constraints.

Short output pattern:

```text
主路径：身份和故事关系先锁住。病因不是细节不够酷，而是角色/镜头/动作还没有共同服务一个清楚设定：{visible evidence}. 先保住脸、轮廓、服装道具、姿态和世界观，再修光影、镜头和背景；文生图重做时必须复述这些身份锚点，不能只写“更电影感/更高级”。
```

## Clarify Intent / Collect References Main Route

Use when the image has many symbols or style cues but no clear goal, theme, story, audience, or benchmark.

Main disease usually belongs to:

- unclear intent;
- missing positioning;
- ambiguous audience;
- no reference standard;
- symbols without a shared premise.

Check:

- What is the image trying to make the viewer remember?
- Is this a poster, cover, concept, mood image, product visual, or story scene?
- What is the intended audience or platform?
- Which symbol is supposed to be the anchor?
- What reference direction would define success?

Default prescription:

- do not force a confident diagnosis;
- state what is unclear;
- give 1-2 plausible directions;
- ask for or recommend a reference/positioning decision;
- only then write prompt advice.

Short output pattern:

```text
主路径：先补定位/参考。病因不是某个细节坏，而是画面符号很多但共同主题不清：{visible evidence}. 先决定它是{route A}还是{route B}，再谈生成或修图；现在直接写 prompt 会让模型替你乱猜方向。
```
